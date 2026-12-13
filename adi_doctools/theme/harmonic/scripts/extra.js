import { Polyfill } from './polyfill.js'
import { Links } from './links.js'
import { PageActions } from './page_actions.js'
import { Versioned } from './versioned.js'
import { Search } from './search.js'
import { ContentActions } from './content_actions.js'
import { Carousel } from './carousel.js'
import { Zoom } from './zoom.js'
import { Domain } from './domain.js'
import { LLM } from './llm.js'
import { Footer } from './footer.js'
import { Service } from './service.js'
import { Back } from './back.js'

export default function Extra (){
  new Service(app)
  new Polyfill(app)
  let on_ready = () => {
    new Back(app)
    new Links(app)
    new Versioned(app)
    new PageActions(app)
    new Search(app)
    new ContentActions(app)
    new Carousel(app)
    new Zoom(app)
    new Domain(app)
    new LLM(app)
    new Footer(app)
  }

  if (document.readyState === 'loading')
    document.addEventListener('DOMContentLoaded', on_ready, { once: true });
  else
    on_ready()
}

Extra()
