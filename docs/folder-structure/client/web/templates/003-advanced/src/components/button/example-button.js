import { buttonStyles } from './example-button.styles.js'

const variants = ['primary', 'secondary']
const defaultVariant = 'primary'

class ExampleButton extends HTMLElement {
    static get observedAttributes() {
        return ['variant', 'text', 'disabled']
    }

    constructor() {
        super()

        const shadow = this.attachShadow({ mode: 'open' })

        shadow.adoptedStyleSheets = [buttonStyles]
        shadow.innerHTML = `<button type="button"><slot></slot></button>`

        this._button = shadow.querySelector('button')
        this._slot = shadow.querySelector('slot')
    }

    connectedCallback() {
        this._updateText()
        this._updateVariant()
        this._updateDisabled()
    }

    get variant() {
        const variant = this.getAttribute('variant')

        if (!variants.includes(variant)) return defaultVariant

        return variant
    }

    set variant(value) {
        this.setAttribute('variant', value)
    }

    get disabled() {
        return this.hasAttribute('disabled')
    }

    set disabled(value) {
        this.toggleAttribute('disabled', Boolean(value))
    }

    attributeChangedCallback(name, oldValue, newValue) {
        if (oldValue === newValue) return

        if (name === 'text') return this._updateText()

        if (name === 'variant') return this._updateVariant()

        if (name === 'disabled') return this._updateDisabled()
    }

    _updateText() {
        this._slot.textContent = this.getAttribute('text') || 'Action'
    }

    _updateVariant() {
        this._button.classList.remove(...variants)
        this._button.classList.add(this.variant)
    }

    _updateDisabled() {
        this._button.disabled = this.disabled
    }
}

customElements.define('example-button', ExampleButton)
