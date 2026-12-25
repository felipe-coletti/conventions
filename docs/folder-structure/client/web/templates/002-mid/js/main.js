import { updateCounter } from './counter.js'

const incrementButton = document.getElementById('increment-button')
const resetButton = document.getElementById('reset-button')

incrementButton.addEventListener('click', () => updateCounter('increment'))
resetButton.addEventListener('click', () => updateCounter('reset'))
