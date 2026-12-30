import { incrementCounter, resetCounter } from './counter.js'

const incrementButton = document.getElementById('increment-button')
const resetButton = document.getElementById('reset-button')

incrementButton.addEventListener('click', incrementCounter)
resetButton.addEventListener('click', resetCounter)
