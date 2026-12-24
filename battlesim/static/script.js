const pokemon = document.querySelectorAll('.pokemon_container');
const moves = document.querySelectorAll('.move');
const text_cont = document.querySelector('.text_container');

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
        text_cont.innerHTML = `What will ${pokeData.name} do?`;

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

async function updateHP(team) {
    const response = await fetch(`hp/${team}`);
    const data = await response.json();
    const cont = pokemon[team];
    
    cont.querySelector('.health_fill').style.setProperty('width', `${(data.cur_hp/data.max_hp)*100}%`);

    if (team === 1) {
        cont.querySelector('p').innerHTML = `${data.cur_hp}/${data.max_hp}`;
    }
}

function waitForClick(element) {
  return new Promise(resolve => {
    element.addEventListener('click', resolve, { once: true });
  });
}

async function waitForDivClick(div) {
  div.style.pointerEvents = 'auto';
  await waitForClick(div);
  div.style.pointerEvents = 'none';
}

async function useMove(id) {
    const response = await fetch(`/move/${id}`);
    const out = await response.json();

    for (let i = 0; i < moves.length; i++) {
        const move = moves[i];
        move.removeEventListener('click',()=>useMove(i));
    }

    for (let x = 0; x < out.length; x++) {
        const i = out[x];
        if (Number.isInteger(i)) {
            updateHP(i);
            await waitForDivClick(text_cont);
            continue;            
        }

        if (i.split(" ")[-1]==="fainted."){
        set pokemon(0,1);
        }
        text_cont.innerHTML = i;
        
        await waitForDivClick(text_cont);
    }
    
    text_cont.innerHTML = `What will ${pokemon[1].querySelector('h1').innerHTML} do?`;

    for (let i = 0; i < moves.length; i++) {
        const move = moves[i];
        move.addEventListener('click',()=>useMove(i));
    }
}

setPokemon(1,0);
setPokemon(2,0);
