#!/bin/bash

set -e

runner_version=2.339.0
runner_version_sha=f0838d46be1acab720e7d01fdb60ff7b3b5b6c763c3de9d045aadfcbbb4a1599
node20_version=20.20.2
node20_version_sha=19e56f0825510207dd904f087fe52faa0a4eb6b2aab5f0ea7a33830d04888b8b
node24_version=24.24.0
node24_version_sha=dde10a3a9dc4b3a942ecd0aef322dd9ed3ad869eebe7988cfba8101efd6ea937
k8s_version=0.9.0
k8s_version_sha=78509114bdf3e6027b51e887c41ddccc7d581acf768c4ced1fbb21dc8c971b52
caddy_version=2.11.9
caddy_version_sha=5b8cb7faf8726a2028ad96a66e54e6e81e8f361bc6175e5d22bbd997cc5177fb

curl -o actions-runner.tar.gz -L https://github.com/actions/runner/releases/download/v${runner_version}/actions-runner-linux-x64-${runner_version}.tar.gz && \
    sha256sum actions-runner.tar.gz && \
    echo "${runner_version_sha} actions-runner.tar.gz" | sha256sum -c && \
    tar xzf actions-runner.tar.gz && rm actions-runner.tar.gz

rm -r ./externals/node*

if [[ "$FORCE_JAVASCRIPT_ACTIONS_TO_NODE24" == "false" ]]; then
    curl -o node20.tar.gz -L https://nodejs.org/dist/v${node20_version}/node-v${node20_version}-linux-x64.tar.gz && \
        sha256sum node20.tar.gz && \
        echo "${node20_version_sha} node20.tar.gz" | sha256sum -c
    tar xzf node20.tar.gz && \
        mv node-v${node20_version}-linux-x64 ./externals/node20 && \
        rm node20.tar.gz
    ./externals/node20/bin/node ./externals/node20/lib/node_modules/npm/bin/npm-cli.js --prefix ./externals/node20 -g update
fi

curl -o node24.tar.gz -L https://nodejs.org/dist/v${node24_version}/node-v${node24_version}-linux-x64.tar.gz && \
    sha256sum node24.tar.gz && \
    echo "${node24_version_sha} node24.tar.gz" | sha256sum -c
tar xzf node24.tar.gz && \
    mv node-v${node24_version}-linux-x64 ./externals/node24 && \
    rm node24.tar.gz
./externals/node24/bin/node ./externals/node24/lib/node_modules/npm/bin/npm-cli.js --prefix ./externals/node24 -g update
rm -r ~/.npm
curl -o actions-runner-k8s.zip -L https://github.com/actions/runner-container-hooks/releases/download/v${k8s_version}/actions-runner-hooks-k8s-${k8s_version}.zip && \
    sha256sum actions-runner-k8s.zip && \
    echo "${k8s_version_sha} actions-runner-k8s.zip" | sha256sum -c
unzip actions-runner-k8s.zip && rm actions-runner-k8s.zip

curl -o caddy.tar.gz -L https://github.com/caddyserver/caddy/releases/download/v${caddy_version}/caddy_${caddy_version}_linux_amd64.tar.gz && \
    sha256sum caddy.tar.gz && \
    echo "${caddy_version_sha} caddy.tar.gz" | sha256sum -c
tar -xzf caddy.tar.gz -C /usr/local/bin caddy && rm caddy.tar.gz
