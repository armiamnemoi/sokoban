import pyxel


class Jeu:
    def __init__(self):
        pyxel.init(160, 160, title="Mon Sokoban")

        # Position du joueur
        self.joueur_x = 1
        self.joueur_y = 1

        # Liste de Murs
        self.murs = [
            (x, 0) for x in range(20)
        ] + [
            (x, 19) for x in range(20)
        ] + [
            (0, y) for y in range(20)
        ] + [
            (19, y) for y in range(20)
        ]

        # Liste de Murs intérieurs
        self.murs += [
            (4, 2), (4, 3), (4, 4),
            (7, 4), (8, 4), (9, 4),
            (12, 6), (12, 7),
            (6, 8), (7, 8),
            (10, 10), (11, 10),
        ]

        # Liste de Caisses
        self.caisses = [
            (3, 3),
            (5, 5),
            (8, 7)
        ]

        # Liste Cases objectifs
        self.objectifs = [
            (14, 14),
            (15, 14),
            (16, 14)
        ]

        # Compteur de déplacements
        self.compteur = 0

        pyxel.run(self.update, self.draw)

    def collision_mur(self, x, y):
        return (x, y) in self.murs

    def deplacer(self, dx, dy):
        nx = self.joueur_x + dx
        ny = self.joueur_y + dy

        # Collision avec un mur
        if self.collision_mur(nx, ny):
            return

        # Si une caisse est présente
        if (nx, ny) in self.caisses:

            caisse_x = nx + dx
            caisse_y = ny + dy

            # Pour vérifier si la caisse peut avancer
            if self.collision_mur(caisse_x, caisse_y):
                return

            if (caisse_x, caisse_y) in self.caisses:
                return

            # Pour déplacer la caisse
            index = self.caisses.index((nx, ny))
            self.caisses[index] = (caisse_x, caisse_y)

        # Pour déplacer le joueur
        self.joueur_x = nx
        self.joueur_y = ny

        # Pour ajouter un déplacement au compteur
        self.compteur += 1

    def update(self):

        # Différents déplacements (droite, gauche, haut et bas)

        if pyxel.btnp(pyxel.KEY_RIGHT):
            self.deplacer(1, 0)

        if pyxel.btnp(pyxel.KEY_LEFT):
            self.deplacer(-1, 0)

        if pyxel.btnp(pyxel.KEY_UP):
            self.deplacer(0, -1)

        if pyxel.btnp(pyxel.KEY_DOWN):
            self.deplacer(0, 1)

        # Pour recommencer la partie

        if pyxel.btnp(pyxel.KEY_R):
            self.__init__()

    def draw(self):
        pyxel.cls(11)

        # Différents affichages (objectifs, murs, caisses, joueur, et compteur)
        
        for x, y in self.objectifs:
            pyxel.rect(x * 8, y * 8, 8, 8, 10)

        for x, y in self.murs:
            pyxel.rect(x * 8, y * 8, 8, 8, 5)

        for x, y in self.caisses:
            pyxel.rect(x * 8, y * 8, 8, 8, 9)


        pyxel.rect(self.joueur_x * 8, self.joueur_y * 8, 8, 8, 12 )
            
        pyxel.text(5, 5, "Deplacements : " + str(self.compteur),7 )

        # Pour vérifier la victoire

        if all(caisse in self.objectifs for caisse in self.caisses):
            pyxel.text(45, 80, "BRAVO !", 7)
            pyxel.text(25, 90, "Tu as gagne !", 7)


    # - Si la case est vide, le personnage avance.
    # - Si la case contient une caisse, il essaie de la pousser.
    # - Si la caisse rencontre un mur ou une autre caisse, elle ne bouge pas.
    # - Si le déplacement est possible, le personnage et la caisse avance.
    # - Utilisation de 8 pixels pour les positions.
    # - Dans draw(), on doit multiplié par 8.


Jeu()
