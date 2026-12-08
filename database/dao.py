from database.DB_connect import DBConnect
from model.stazione import Stazione
class DAO:
    @staticmethod
    
    def get_stazioni():
        cnx = DBConnect.get_connection()
        result =  []
        if(cnx is None): 
            print("Errore di connessione al database")
            return None
        
        cursor =cnx.cursor(dictionary=True)
        query = """SELECT * FROM stazione""" 
        try: 
            cursor.execute(query)
            for row in cursor: 
                result.append(Stazione(
                     id=row["id"],
                    nome=row["nome"],
                    localita=row["localita"],
                    altitudine=row["altitudine"],
                    binari=row["binari"],
                    attiva=bool(row["attiva"])
                ))  
        except Exception as e: 
            print("Errroe durante la query di getstazione")
            result = None
        finally: 
            cursor.close()
            cnx.close()     
        return result
    
    @staticmethod
    def get_tratte_fino_anno(anno): 
        cnx = DBConnect.get_connection()
        result= []
        
        if cnx is None: 
            print("Errore durante la connessione al db")
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT id_stazione1, id_stazione2 FROM tratta WHERE anno <= %s """
        try: 
            cursor.execute(query, (anno,))
            for row in cursor: 
                result.append((row["id_stazione1"], row["id_stazione2"]))
            
        except Exception as e: 
            print("Errrore durante l'esecuzione della query")
        finally: 
            cnx.close()
            cursor.close()
            
            
        return result
    

