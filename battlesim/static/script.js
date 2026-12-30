const pokemon = document.querySelectorAll('.pokemon_container');
const moves = document.querySelectorAll('.move');
const text_cont = document.querySelector('.text_container');
const options = { duration: 1000, easing: 'ease', fill: 'forwards' };
let can_move = true;

function pokeEnter(pic) {
    return pic.animate([
        {transform: 'translateY(-100%)', opacity: 0},
        {transform: 'translateY(0)', opacity: 1}
    ], options).finished;
}

function pokeLeave(pic) {
    return pic.animate([
        {transform: 'translateY(0)', opacity: 1},
        {transform: 'translateY(100%)', opacity: 0}
    ], options).finished;
}

async function setPokeSprite(src,cont) {
    cont.src = src
    await cont.decode();
    await pokeEnter(cont);
}

async function setPokemon(team, num) {
    const response = await fetch(`/poke/${team}/${num}`);
    const pokeData = await response.json();

    await setPokemon2(pokeData, pokemon[team], Boolean(team));
}

async function nextPokemon(team) {
    const response = await fetch(`/poke/next/${team}`);
    const pokeData = await response.json();

    await setPokemon2(pokeData, pokemon[team], Boolean(team));
}

async function setPokemon2(pokeData, cont, user) {
    cont.querySelector('h1').innerHTML = user ? pokeData.name : pokeData.species;
    const hp = pokeData.cur_hp/pokeData.max_hp;
    cont.querySelector('.health_fill').style.setProperty('width', `${hp*100}%`);
    setPokeSprite(pokeData.sprite, cont.querySelector('img'));
    
    if (user) {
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

            move.addEventListener("click",() => {
                if (!can_move) return;
                useMove(i);
            });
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

function waitForTransition(el) {
    return Promise.allSettled(el.getAnimations().map(a => a.finished));
}

async function useMove(id) {
    const response = await fetch(`/move/${id}`);
    const out = await response.json();

    for (let i = 0; i < moves.length; i++) {
        const move = moves[i];
        can_move = false;
    }

    for (let x = 0; x < out.length; x++) {
        const i = out[x];
        if (Number.isInteger(i)) {
            updateHP(i);
            await waitForDivClick(text_cont);
            continue;            
        }

        if (Array.isArray(i)) {
            text_cont.innerHTML = i[0];
            await waitForDivClick(text_cont);
            
            await pokeLeave(pokemon[+i[1]].querySelector('img'));
            await waitForTransition(pokemon[+i[1]]);
            await waitForDivClick(text_cont);
            
            if (!i[1]) {
                await nextPokemon(+i[1]);
                text_cont.innerHTML = `Enemy has sent out ${pokemon[+i[1]].querySelector('h1').innerHTML}.`;
                await waitForDivClick(text_cont);
            } else {
                
            }
                        
            break;
        }

        text_cont.innerHTML = i;
        
        await waitForDivClick(text_cont);
    }
    
    text_cont.innerHTML = `What will ${pokemon[1].querySelector('h1').innerHTML} do?`;

    for (let i = 0; i < moves.length; i++) {
        const move = moves[i];
        can_move = true;
    }
}

setPokemon(0,0);
setPokemon(1,0);
