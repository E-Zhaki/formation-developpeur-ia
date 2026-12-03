export function sumArray(arr) {
    let total = 0;
    for (let nombre of arr){
        total = nombre + total
    }
    return total;
}