const countDisplay = document.getElementById('count-display')

let count = 0

const incrementCounter = () => count += 1
const resetCounter = () => count = 0

export const updateCounter = (action) => {
    if (action === 'increment') {
        incrementCounter()
    } else if (action === 'reset') {
        resetCounter()
    } else {
        console.log('Invalid action')
    }

    countDisplay.textContent = count
}
