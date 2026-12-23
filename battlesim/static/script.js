const pokemon = document.querySelectorAll('.pokemon_container');
const moves = document.querySelectorAll('.move');

async function setPokemon(team, num) {
    const cont = pokemon[team-1];
    const response = await fetch(`/poke/${team}/${num}`);
    const pokeData = await response.json();

    cont.querySelector('h1').innerHTML = team === 2 ? pokeData.name : pokeData.species;
    cont.querySelector('img').src = pokeData.sprite;
    const hp = pokeData.cur_hp/pokeData.max_hp;
    cont.querySelector('.health_fill').style.setProperty('width', `${hp*100}%`);
    
    if (team === 2) {
        cont.querySelector('p').innerHTML = `${pokeData.cur_hp}/${pokeData.max_hp}`;
        for (let i = 0; i < moves.length; i++) {
            const move = moves[i];
            const moveName = pokeData.moves[i];

            if (moveName === undefined) {
                move.innerHTML = "None";
            } else {
                move.innerHTML = moveName;
            }

            move.addEventListener("click",() => useMove(i));
        }
    }
}

async function useMove(id) {
    const response = await fetch(`/move/1/${id}`);
    const out = await response.text();
    const text_cont = document.querySelector('.text_container');

    text_cont.innerHTML = out;
}

setPokemon(1,0);
setPokemon(2,0);
