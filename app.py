from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return '''

<!DOCTYPE html>
<html>

<head>

<title>Eres mi Galaxia Jonathan 💗</title>

<style>

body{

margin:0;
overflow:hidden;
background:black;
font-family:Arial;
color:white;

}

#inicio{

height:100vh;

display:flex;
justify-content:center;
align-items:center;
flex-direction:column;

text-align:center;

}

#galaxia{

display:none;

height:100vh;
position:relative;

}

h1{

font-size:50px;

text-shadow:
0 0 20px hotpink;

}

button{

padding:18px 35px;

border:none;
border-radius:40px;

background:
linear-gradient(
45deg,
#ff4fa3,
#ff80c0
);

font-size:20px;

color:white;

cursor:pointer;

box-shadow:
0 0 25px hotpink;

}

.centro{

position:absolute;

top:50%;
left:50%;

transform:
translate(-50%,-50%);

font-size:120px;

filter:
drop-shadow(
0 0 30px hotpink
);

}

.orbita{

position:absolute;

top:50%;
left:50%;

animation:
rotar linear infinite;

width:0;
height:0;

}

.corazon{

width:80px;
height:80px;

background:#ff4fa3;

position:absolute;

transform:
rotate(-45deg);

cursor:pointer;

box-shadow:
0 0 25px hotpink;

}

.corazon:before,
.corazon:after{

content:"";

position:absolute;

width:80px;
height:80px;

background:#ff4fa3;

border-radius:50%;

}

.corazon:before{

top:-40px;

}

.corazon:after{

left:40px;

}

.texto{

transform:
rotate(45deg);

position:absolute;

width:100%;

top:22px;

font-size:12px;

text-align:center;

z-index:100;

}

#nota{

display:none;

position:fixed;

top:50%;
left:50%;

transform:
translate(-50%,-50%);

width:320px;

padding:30px;

background:
rgba(
0,0,0,.9
);

border-radius:20px;

text-align:center;

box-shadow:
0 0 30px hotpink;

z-index:999;

}

.estrella{

position:absolute;

width:3px;
height:3px;

background:white;

border-radius:50%;

animation:
caer linear infinite;

}

@keyframes caer{

from{

transform:
translateY(-10px);

opacity:1;

}

to{

transform:
translateY(100vh);

opacity:0;

}

}

@keyframes rotar{

from{

transform:
rotate(0deg);

}

to{

transform:
rotate(360deg);

}

}

</style>

</head>

<body>


<div id="inicio">

<h1>

💗 Eres mi Galaxia Jonathan 💗

</h1>

<p>

Hay algo que destaca entre millones de estrellas...
Eres tú, tú linda cara, tú sonrisa y tú hermosa alma...
</p>

<br>

<button
onclick="iniciar()">

✨ Iniciar viaje ✨

</button>

<br><br>

<p>

Entre millones de estrellas,
terminé encontrándote a ti.

<br><br>

— Danna 💗

</p>

</div>



<div id="galaxia">

<div class="centro">

🌌

</div>


<div class="orbita"
style="animation-duration:60s;">

<div class="corazon"
style="left:260px"

onclick="mostrar(
'🥊',
'Millones de estrellas. Pero una siempre brilla y destaca más. Esa estrella eres tú, tú en el ring.'
)">

<div class="texto">

🥊 EL MEJOR BOXEADOR

</div>

</div>

</div>



<div class="orbita"
style="animation-duration:70s;">

<div class="corazon"
style="left:-260px"

onclick="mostrar(
'💗',
'Pelas en el ring, y mi corazón pelea por ti.'
)">

<div class="texto">

💗 Mi corazón es tuyo

</div>

</div>

</div>



<div class="orbita"
style="animation-duration:80s;">

<div class="corazon"
style="top:-260px"

onclick="mostrar(
'❤️',
'Si el ring es tu vida, amarte es la mía.'
)">

<div class="texto">

❤️ Te Amo

</div>

</div>

</div>



<div class="orbita"
style="animation-duration:90s;">

<div class="corazon"
style="top:260px"

onclick="mostrar(
'✨',
'No le pediré nada más a Dios, porque mientras estés tú en mi vida tengo todo lo que alguna vez soñe.'
)">

<div class="texto">

✨Me gustas

</div>

</div>

</div>


<!-- otros 4 -->

<div class="orbita"
style="animation-duration:75s;">
<div class="corazon"
style="left:180px;top:180px"
onclick="mostrar('🌙 Permíteme amarte','Aunque sea poquito cada día.')">
<div class="texto">🌙 Mi solecito</div>
</div>
</div>

<div class="orbita"
style="animation-duration:75s;">
<div class="corazon"
style="left:-180px;top:-180px"
onclick="mostrar('💌 ','Siempre en mi vida,siempre en mi corazón.')">
<div class="texto">💌 Te quiero Siempre</div>
</div>
</div>

<div class="orbita"
style="animation-duration:55s;">
<div class="corazon"
style="left:-180px;top:180px"
onclick="mostrar('👻 No llores por un bobo','Menso')">
<div class="texto"> 👻 Jesusito</div>
</div>
</div>

<div class="orbita"
style="animation-duration:85s;">
<div class="corazon"
style="left:180px;top:-180px"
onclick="mostrar('😽 Cállate que asco','Quiero estar siempre a tu lado.')">
<div class="texto">😽 Guapo</div>
</div>
</div>

</div>



<div id="nota">

<h2 id="titulo"></h2>

<p id="texto"></p>

<br>

<button
onclick="cerrar()">

Cerrar 💗

</button>

</div>


<script>

function iniciar(){

document.getElementById(
"inicio"
).style.display="none";

document.getElementById(
"galaxia"
).style.display="block";

}

function mostrar(titulo,texto){

document.getElementById(
"titulo"
).innerHTML=titulo;

document.getElementById(
"texto"
).innerHTML=texto;

document.getElementById(
"nota"
).style.display="block";

}

function cerrar(){

document.getElementById(
"nota"
).style.display="none";

}

for(let i=0;i<250;i++){

let e=
document.createElement(
"div"
);

e.className=
"estrella";

e.style.left=
Math.random()*100+"%";

e.style.top=
Math.random()*100+"%";

e.style.animationDuration=
Math.random()*10+5+"s";

document.body.appendChild(
e
);

}

</script>

</body>
</html>

'''

if __name__=="__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )