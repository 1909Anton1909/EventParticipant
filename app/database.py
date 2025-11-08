from peewee import *



def connect_db():

    mysql_db = MySQLDatabase(
                            'RobA1234_Event',
                             user='RobA1234_API',
                             password='1909',
                             host='10.11.13.118',
                             port=3306
                             )

    return mysql_db

if __name__ == "__main__":
    print(connect_db().connect())
