const pokemon = document.querySelectorAll('.pokemon_container');
const moveList = ['a','b','c','d'];
const moves = document.querySelectorAll('.move');
for (let i = 0; i < moves.length; i++) {
    const element = moves[i];
    element.innerHTML = moveList[i];
    element.addEventListener('click', function() {
    });
}

