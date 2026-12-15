from database.DB_connect import DBConnect
from model.magazzino import Magazzino
from model.connessioni import Connessione


class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    @staticmethod
    def get_magazzini(year):

        conn = DBConnect.get_connection()
        magazzini = {}

        cursor = conn.cursor(dictionary=True)
        query = """ SELECT DISTINCT m.id, m.nome, m.citta, m.superficie, m.capienza, m.attivo
                    FROM magazzino m, rotta r
                    WHERE r.anno <= %s AND (m.id = r.id_magazzino1 OR m.id = r.id_magazzino2) 
                    ORDER BY m.nome """

        cursor.execute(query, (year,))
        for row in cursor:
            if magazzini.get(row['id']) is None:
                magazzini[row['id']] = Magazzino(**row)

        cursor.close()
        conn.close()
        return magazzini

    @staticmethod
    def get_connessioni(magazzini, year):

        conn = DBConnect.get_connection()
        connessioni = {}

        cursor = conn.cursor(dictionary=True)
        query = """ SELECT id_magazzino1, id_magazzino2, distanza, tipo_strada, durata
                    FROM rotta
                    WHERE anno <= %s """

        cursor.execute(query, (year,))
        for row in cursor:
            m1 = magazzini.get(row['id_magazzino1'])
            m2 = magazzini.get(row['id_magazzino2'])

            if m1 is not None and m2 is not None and (m1, m2) not in connessioni:
                connessioni[m1, m2] = Connessione(m1, m2, row['distanza'], row['tipo_strada'], row['durata'])

        cursor.close()
        conn.close()
        return connessioni

