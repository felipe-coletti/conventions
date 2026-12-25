const incrementButton = document.getElementById('increment-button')
const countDisplay = document.getElementById('count-display')

let count = 0

const incrementCounter = () => {
    count += 1

    countDisplay.textContent = count
}

incrementButton.addEventListener('click', incrementCounter)
