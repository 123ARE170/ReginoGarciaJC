#importando el elemento nodeo 
from s02t0201_inked_list import node 

#empezar
class Stack: 
    #constructor la definicion de stack 
    def _init_(self): 
        self.top = None
        self.size = None  

    #verifica si esta vacia 
    def is_empty(self):
        return self.size == 0 
    #MEtodo push 
    def push(self, data):
        new_node = node(data)
        new_node.next = self.top 
        self.top = new_node
        self.size += 1 

    # metodo pop 
    def pop(self): 
        #si esta vacio el  stack 
        if self.is_empty(): 
            return None
        popped_node = self.top.data 
        self.top = self.top.next 
        self.size -=1 
        return popped_value 

    #peek 
    # la operacion peek nos permite inspeccionar el elemento del top sin retirarlo 
    def peak(self): 
        return self.top.data 
    #borrando de la pila 
    def clear(self): 
        self.top = None 
        self.size= 0

        #retorna el tamaño de la pila 
        def get_size(self): 
            return self.size 

        #impotar el stack 
        current = self.top 
        Stack_values = []
        while current: 
            Stack_values.append(current.data) 
            current= current.mext 
            print(Stack_values) 

#crear funcion principal 
def  main(): 
    #creo stack 
    my_Stack=Stack() 
    #agregar 
    book_Stack,push=("investor coach")
    book_Stack-push=("vivir de las fibras") 
    book_Stack.push=("pequeño cerdo capitalista") 
    book_Stack.push=("Money coach")
    book_Stack-push=("padre rico padre pobre") 
 

   
    #orde para leer los libros 
    print("para volverte maestro") 
    print("de las finanzas personales") 
    print("debes leeer los libros en el siguiente orden:") 
    while not book_Stack.is_empty(): 
        print(book_Stack.pop()) 


    #
    if __name__== "_main_":
        main() 
