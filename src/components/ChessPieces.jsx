import React from "react";
import { assetUrl } from "@/lib/assets";
const PIECE_NAMES = {
    p: "Pawn",
    n: "Knight",
    b: "Bishop",
    r: "Rook",
    q: "Queen",
    k: "King",
};
/**
 * Renders the repository's canonical chess piece PNG sprites (from resources/assets/pieces/bases/).
 */
export function ChessPiece({ type, color, className = "h-full w-full" }) {
    const src = assetUrl(`/chess/pieces/${color}${type}.png`);
    const alt = `${color === "w" ? "White" : "Black"} ${PIECE_NAMES[type]}`;
    return (<img src={src} alt={alt} draggable={false} className={`${className} select-none object-contain drop-shadow-[0_1px_2px_rgba(0,0,0,0.45)]`}/>);
}
