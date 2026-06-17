class Animal {
    sonido() {
        console.log("El animal hace un sonido");
    }
}
class Gato extends Animal {
    sonido() {
        console.log("Miau");
    }
}
class Perro extends Animal {
    sonido() {
        console.log("Guau");
    }
}
const a1 = new Gato();
const a2 = new Perro();
a1.sonido();
a2.sonido();
