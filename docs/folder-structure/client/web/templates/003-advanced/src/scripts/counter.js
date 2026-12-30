const countDisplay = document.getElementById('count-display')

let count = 0

const setCount = (value) => {
    count = value

    countDisplay.textContent = count
}

export const incrementCounter = () => setCount(count + 1)
export const resetCounter = () => setCount(0)
