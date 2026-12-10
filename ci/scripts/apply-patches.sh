#!/bin/bash

apply-patches ()
(
	usage="apply-patches <run_id|run_url> [options]

Examples:
    $ apply-patches 123456789 --repo=my-repo
    $ apply-patches 123456789 --repo=personal-account/my-repo
    $ apply-patches 123456789 --repo=my-repo --artifact=my-patches

Options:

    --repo=<name>       GitHub repository name, may contain owner.
    --artifact=<name>   Artifact name (default: llm-patches).

Environment:

    GITHUB_TOKEN: Token to use.
    GITHUB_PROXY: Alternative gateway.
"
	history=1000

	red= green= yellow= blue= bold= reset=
	if [[ -t 1 && -z "$NO_COLOR" ]]; then
		red=$'\e[31m' green=$'\e[32m' yellow=$'\e[33m' blue=$'\e[34m' bold=$'\e[1m' reset=$'\e[0m'
	fi

	die () { echo "${red}apply-patches: $*${reset}" >&2; exit 1; }
	ask () {
		local reply prompt="${1/\[/${blue}[}"
		read -r -p "${prompt/\]/]${reset}}" reply || echo
		printf '%s' "$reply"
	}

	repository=
	run_id=
	artifact="llm-patches"
	api="${GITHUB_PROXY:-https://api.github.com}"
	api="${api%/}"
	token="$GITHUB_TOKEN"

	for arg; do
		case "$arg" in
		--help|-h)
			printf '%s' "$usage"
			exit 0
			;;
		--repo=*)
			repository="${arg#--repo=}"
			;;
		--artifact=*)
			artifact="${arg#--artifact=}"
			;;
		--repo|--artifact)
			die "missing $arg= value (e.g. $arg=name)"
			;;
		-*)
			die "unknown option $arg"
			;;
		*)
			[[ -z "$run_id" ]] || die "unexpected argument $arg"
			run_id="$arg"
			;;
		esac
	done

	if [[ "$run_id" =~ github\.com/([^/]+/[^/]+)/actions/runs/([0-9]+) ]]; then
		[[ -n "$repository" ]] || repository="${BASH_REMATCH[1]}"
		run_id="${BASH_REMATCH[2]}"
	fi
	[[ "$run_id" =~ ^[0-9]+$ ]] || die "missing run_id, see --help"
	[[ -n "$repository" ]] || die "missing --repo, see --help"
	[[ "$repository" == */* ]] || repository="analogdevicesinc/$repository"

	for tool in git curl jq unzip; do
		command -v "$tool" > /dev/null || die "$tool not found"
	done
	git rev-parse --is-inside-work-tree > /dev/null 2>&1 || die "not in a git worktree"
	[[ ! -d $(git rev-parse --git-path rebase-apply) && ! -d $(git rev-parse --git-path rebase-merge) ]] ||
		die "a git am/rebase is in progress, finish it first"

	if [[ -z "$token" ]]; then
		token=$(printf 'protocol=https\nhost=github.com\n\n' |
			GIT_TERMINAL_PROMPT=0 git credential fill 2> /dev/null |
			sed -n 's/^password=//p')
	fi
	[[ -n "$token" || -n "$GITHUB_PROXY" ]] || die "no token, set GITHUB_TOKEN or GITHUB_PROXY"
	headers=(-H "Accept: application/vnd.github+json")
	[[ -z "$token" ]] || headers+=(-H "Authorization: Bearer $token")

	echo "Fetching '$artifact' at '$repository' run '$run_id'"
	artifact_id=$(curl -fsSL "${headers[@]}" \
		"$api/repos/$repository/actions/runs/$run_id/artifacts?per_page=100" |
		jq -r --arg name "$artifact" \
			'first(.artifacts[] | select(.name == $name and (.expired | not)) | .id) // empty')
	[[ -n "$artifact_id" ]] || die "artifact '$artifact' at '$repository' run '$run_id' not found or expired"

	patches_dir=$(mktemp -d -t "$artifact.XXXXXX") || die "mktemp failed"
	if ! curl -fsSL "${headers[@]}" -o "$patches_dir/artifact.zip" \
		"$api/repos/$repository/actions/artifacts/$artifact_id/zip" ||
	   ! unzip -q "$patches_dir/artifact.zip" -d "$patches_dir"; then
		rm -rf "$patches_dir"
		die "failed to download artifact $artifact_id"
	fi
	rm "$patches_dir/artifact.zip"

	shopt -s nullglob
	patches=("$patches_dir"/*.patch "$patches_dir"/*.diff)
	(( ${#patches[@]} )) || die "no patches at '$patches_dir'"

	patch_subject () {
		local subject
		subject=$(git mailinfo /dev/null /dev/null < "$1" 2> /dev/null | sed -n 's/^Subject: //p')
		printf '%s' "${subject:-$(basename "$1")}"
	}

	fixup_target () {
		local subject="$1"
		while [[ "$subject" =~ ^(fixup|squash|amend)!\ (.*) ]]; do
			subject="${BASH_REMATCH[2]}"
		done
		git log -n "$history" --format='%H %s' "$start_head" |
			subject="$subject" awk 'index(substr($0, 42), ENVIRON["subject"]) == 1 { print $1; exit }'
	}

	echo "Patches at '${blue}$patches_dir${reset}':"
	for patch in "${patches[@]}"; do
		echo "  $(patch_subject "$patch")"
	done
	echo
	case "$(ask "Review patches? [Y/n]: ")" in
		[nN]*) exit 0 ;;
	esac

	start_head=$(git rev-parse HEAD)
	stashed=
	pending=
	applied=()
	kept=()
	skipped=()
	failed=()

	summary () {
		local list
		local -A titles=(
			[applied]="Committed on top of HEAD"
			[kept]="Left uncommitted on the working tree"
			[skipped]="Skipped"
			[failed]="Did not apply"
		)
		local -A colors=([applied]="$green" [kept]="$blue" [skipped]="$yellow" [failed]="$red")
		for list in applied kept skipped failed; do
			local -n subjects="$list"
			(( ${#subjects[@]} )) || continue
			echo
			echo "${colors[$list]}${titles[$list]}:${reset}"
			printf '  %s\n' "${subjects[@]}"
		done
	}

	stash_pop () {
		[[ -n "$stashed" ]] || return 0
		stashed=
		git stash pop -q && return 0
		summary
		die "uncommitted changes conflict with the applied patch, resolve them and run 'git stash drop'"
	}

	cancel () {
		trap - INT
		echo
		[[ ! -d $(git rev-parse --git-path rebase-apply) ]] || git am --abort
		[[ -z "$pending" ]] || git reset -q --hard HEAD~
		stash_pop
		summary
		echo "${red}apply-patches cancelled${reset}"
		exit 130
	}
	trap cancel INT

	count=0
	for patch in "${patches[@]}"; do
		subject=$(patch_subject "$patch")
		echo
		echo "${bold}[$((++count))/${#patches[@]}] ${blue}$subject${reset}"

		target=
		[[ ! "$subject" =~ ^(fixup|squash|amend)!\  ]] || target=$(fixup_target "$subject")
		if [[ "$subject" =~ ^(fixup|squash|amend)!\  && -z "$target" ]]; then
			echo "  ${yellow}warning:${reset} target commit not in the last $history commits, was the branch rewritten after the review?"
		fi

		email=$(git mailinfo /dev/null /dev/null < "$patch" 2> /dev/null | sed -n 's/^Email: //p')
		if [[ "$subject" == amend!* && -n "$email" ]]; then
			email="$email" awk '
				/^(---|diff --git )/ { body = 1 }
				!body && index($0, "Signed-off-by: ") == 1 &&
					substr($0, length($0) - length(ENVIRON["email"]) - 1) == "<" ENVIRON["email"] ">" { next }
				{ print }
			' "$patch" > "$patch.tmp" && mv "$patch.tmp" "$patch"
		fi

		if [[ -n $(git status --porcelain --untracked-files=no) ]]; then
			git stash push -q -m "apply-patches" || die "git stash failed"
			stashed=1
		fi

		if ! error=$(git am -q -3 --empty=keep "$patch" 2>&1); then
			git am --abort 2> /dev/null
			error=$(git apply --check "$patch" 2>&1) || true
			stash_pop
			echo "  ${red}does not apply:${reset}"
			grep -v '^hint:' <<< "$error" | sed 's/^/    /'
			failed+=("$subject")
			continue
		fi
		pending=1

		git show --stat --patch HEAD

		if [[ "$subject" == amend!* && -n "$target" ]]; then
			git log -1 --format=%B "$target" | git stripspace > "$patches_dir/old-message"
			git log -1 --format=%b HEAD | git stripspace > "$patches_dir/new-message"
			echo
			git -C "$patches_dir" diff --no-index --quiet old-message new-message &&
				echo "  ${yellow}warning:${reset} message unchanged, nothing to amend" ||
				git -C "$patches_dir" diff --no-index old-message new-message
		fi

		echo
		echo "Keep patch?"
		echo "  a) Apply commit"
		echo "  k) Keep on working tree"
		echo "  s) Skip"
		echo "  q) Quit"
		echo
		choice=$(ask "Select an option [a/k/s/q]: ")
		case "$choice" in
		a)
			pending=
			stash_pop
			applied+=("$subject")
			;;
		k)
			# Pop over the commit, a dirty file would block the pop.
			pending=
			applied+=("$subject")
			stash_pop
			unset 'applied[-1]'
			git reset -q HEAD~
			kept+=("$subject")
			;;
		*)
			git reset -q --hard HEAD~
			pending=
			stash_pop
			skipped+=("$subject")
			[[ "$choice" != q ]] || break
			;;
		esac
	done
	trap - INT

	summary

	exit $(( ${#failed[@]} > 0 ))
)

if [[ "${BASH_SOURCE[0]}" == "$0" ]]; then
	apply-patches "$@"
fi
