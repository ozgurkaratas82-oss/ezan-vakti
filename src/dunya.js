import {nearestPlace,timesFor,places} from 'mihrab-methods/diyanet';
window.EZAN_DUNYA={nearestPlace,timesFor,places:typeof places==='function'?places():places};
