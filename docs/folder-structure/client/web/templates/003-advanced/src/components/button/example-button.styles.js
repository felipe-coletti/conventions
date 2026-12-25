const sheet = new CSSStyleSheet()

sheet.replaceSync(`
    :host {
        display: inline-block;
        font-family: inherit;
    }
        
    button {
        align-items: center;
        border-radius: 0.25rem;
        cursor: pointer;
        display: flex;
        font-size: 0.875rem;
        font-weight: bold;
        justify-content: center;
        padding: 0.75rem;
    }

    button:focus-visible {
        outline: 2px solid var(--color-accent);
        outline-offset: 2px;
    }

    button:disabled {
        cursor: not-allowed;
        opacity: 0.5;
    }

    button.primary {
        background-color: var(--color-accent);
        border: none;
        color: var(--color-surface);
    }

    button.secondary {
        background-color: transparent;
        border: 1px solid var(--color-border);
        color: var(--color-text-secondary);
    }

    button.secondary:hover:enabled {
        background-color: var(--color-background);
    }
`)

export const buttonStyles = sheet
