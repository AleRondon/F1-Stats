import logging
from ressources.constants import LOG_FILE, LOG_FORMAT

logger = logging.getLogger(__name__)
logging.basicConfig(filename=LOG_FILE, level=logging.INFO, format=LOG_FORMAT)

class DriverRanking:
    def __init__(self,round_number:int,car_number:int,car_position:int,car_points:int,championship_chance:bool,championship_probability:int, p1: int, p2: int, p3: int, p4: int, p5: int, p6: int, p7: int, p8: int, p9: int, p10: int, p11: int, p12: int, p13: int, p14: int, p15: int, p16: int, p17: int, p18: int, p19: int, p20: int, p21: int, p22: int, dns:int, dnf: int, dsq: int):
        self.round_number: int = round_number
        self.car_number: int = car_number
        self.car_position: int = car_position
        self.car_points: int = car_points
        self.championship_chance: bool = championship_chance
        self.championship_probability: int = championship_probability
        self.p1: int = p1
        self.p2: int = p2
        self.p3: int = p3
        self.p4: int = p4
        self.p5: int = p5
        self.p6: int = p6
        self.p7: int = p7
        self.p8: int = p8
        self.p9: int = p9
        self.p10: int = p10
        self.p11: int = p11
        self.p12: int = p12
        self.p13: int = p13
        self.p14: int = p14
        self.p15: int = p15
        self.p16: int = p16
        self.p17: int = p17
        self.p18: int = p18
        self.p19: int = p19
        self.p20: int = p20
        self.p21: int = p21
        self.p22: int = p22
        self.dns: int = dns
        self.dnf: int = dnf
        self.dsq: int = dsq
        self.round_number: int = round_number
        self.car_number: int = car_number
        self.car_position: int = car_position
        self.car_points: int = car_points
        self.championship_chance: bool = championship_chance
        self.championship_probability: int = championship_probability
        self.p1: int = p1
        self.p2: int = p2
        self.p3: int = p3
        self.p4: int = p4
        self.p5: int = p5
        self.p6: int = p6
        self.p7: int = p7
        self.p8: int = p8
        self.p9: int = p9
        self.p10: int = p10
        self.p11: int = p11
        self.p12: int = p12
        self.p13: int = p13
        self.p14: int = p14
        self.p15: int = p15
        self.p16: int = p16
        self.p17: int = p17
        self.p18: int = p18
        self.p10: int = p19
        self.p20: int = p20
        self.p21: int = p21
        self.p22: int = p22
        self.dnf: int = dnf
        self.dsq: int = dsq


    def add_to_db(self,sql_connection) -> None:
        sql_cursor = sql_connection.cursor()
        try:
            sql_cursor.execute('''INSERT INTO DriversRanking (round_number,car_number,car_position,car_points,championship_chance) VALUES (?,?,?,?,?)''',(self.round_number,self.car_number,self.car_position,self.car_points,self.championship_chance,))
            sql_connection.commit()
            logger.info(f'Ranking added to DB for car: {self.car_number} in position {self.car_position} with {self.car_points} after round No. {self.round_number}. Championship chances: {self.championship_chance}.')
        except Exception as e:
            logger.error(f'Error {e} detected when trying to commit ranking for car No. {self.car_number} in round No. {self.round_number}')
    
