import mysql.connector

from app.models.product import Product


class ProductRepository:

    def __init__(self):
        self.connection = mysql.connector.connect(host="localhost",user="root",password="password", database="ProductDB")

    # --------------------------------
    # GET ALL PRODUCTS
    # --------------------------------

    def get_all(self):
        #A cursor is used to execute SQL commands.
        cursor = self.connection.cursor(dictionary=True)#dictionary=True means the database result will come as a dictionary.
        cursor.execute("SELECT * FROM products")#Get all columns and all rows from the products table.
        rows = cursor.fetchall()#fetchall() gets all the results.
        cursor.close()
        return [Product(**row) for row in rows]#copy all products data


    # GET PRODUCT BY ID
    

    def get_by_id(self, product_id: int):
        cursor = self.connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM products WHERE id = %s",(product_id,))
        row = cursor.fetchone()#fetchone() gets one record.
        cursor.close()

        if row is None:
            return None

        return Product(**row)#convert the database row into a Product object.

    
    # CREATE PRODUCT
                                        #product_data: dict means the product information comes as a dictionary.
    def create(self, product_data: dict):#This method adds a new product to the database.
        cursor = self.connection.cursor()#Create a cursor.
        query = """INSERT INTO products (name, price, description, stock) VALUES (%s, %s, %s, %s) """#Add a new record to the database.

        values = (
            product_data["name"],
            product_data["price"],
            product_data["description"],
            product_data["stock"]
        )

        cursor.execute(query, values)#This sends the SQL query and values to MySQL.
        self.connection.commit()#Save the change permanently in the database.
        product_id = cursor.lastrowid
        cursor.close()

        return self.get_by_id(product_id)#Get the newly created product

    
    # UPDATE PRODUCT


    def update(self, product_id: int, product_data: dict):
        cursor = self.connection.cursor()
        query = """UPDATE products SET name = %s, price = %s,description = %s,stock = %s WHERE id = %s """

        values = (
            product_data["name"],
            product_data["price"],
            product_data["description"],
            product_data["stock"],
            product_id
        )

        cursor.execute(query, values)
        affected_rows = cursor.rowcount#It checks how many rows were changed in the database.
        self.connection.commit()
        cursor.close()

        if affected_rows == 0:
            return None

        return self.get_by_id(product_id)

    
    # DELETE PRODUCT
    

    def delete(self, product_id: int):
        cursor = self.connection.cursor()
        cursor.execute("DELETE FROM products WHERE id = %s",(product_id,))
        affected_rows = cursor.rowcount#It checks how many rows were changed in the database.
        self.connection.commit()
        cursor.close()

        if affected_rows == 0:
            return None

        return self.get_by_id(product_id)