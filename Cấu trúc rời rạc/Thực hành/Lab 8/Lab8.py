
from collections import OrderedDict
#Ex 1
print("Ex 1: ")
Andersen = {"The Emperor’s New Clothes", "The Little Mermaid", "The Little Match Girl", "The Snow Queen"}
print(Andersen)

#Ex 2
print("Ex 2: ")
Shakespeare = {"Romeo and Juliet", "Hamlet", "King Lear", "Macbeth", "A Midsummer Night’s Dream", "A Comedy of Errors"}
print(Shakespeare)

#Ex 3
print("Ex 3: ")
Tragedy = {"Medea", "Octavia", "Oedipus", "Ur-Hamlet",
          "Romeo and Juliet", "Hamlet", "King Lear", "Macbeth"}

Comedy = {"The Three Musketeer", "The Clouds",
          "A Midsummer Night’s Dream", "A Comedy of Errors"}

Uncategory = {"Don Quixote", "Rapunzel", "Cinderella", "The Emperor’s New Clothes",
              "The Little Mermaid", "The Little Match Girl",
              "The Snow Queen"}
print(Tragedy)
print(Comedy)
print(Uncategory)

#Ex 4
print("Ex 4: ")
Shakespeare_Tragedy = Shakespeare - Tragedy
print(Shakespeare_Tragedy)

#Ex 5
print("Ex 5: ")
Andersen_Comedy = Andersen.intersection(Comedy)
print(Andersen_Comedy)

#Ex 6
print("Ex 6: ")
def is_relation(a, b, c, d, relation):
    if relation == "subset":
        result = a.issubset(b)
        message = "is subset of" if result else "is not subset of"
    elif relation == "superset":
        result = a.issuperset(b)
        message = "is superset of" if result else "is not superset of"
    elif relation == "disjoint":
        result = a.isdisjoint(b)
        message = "is disjoint of" if result else "is not disjoint of"
    else:
        return ""
    
    print(c,message,d)

relations = [
    (Andersen_Comedy, Shakespeare, "Andersen_Comedy", "Shakespeare"),
    (Andersen_Comedy, Andersen, "Andersen_Comedy", "Andersen"),
    (Andersen_Comedy, Tragedy, "Andersen_Comedy", "Tragedy"),
    (Andersen_Comedy, Comedy, "Andersen_Comedy", "Comedy"),
    (Andersen_Comedy, Uncategory, "Andersen_Comedy", "Uncategory"),
    (Shakespeare_Tragedy, Shakespeare, "Shakespeare_Tragedy", "Shakespeare"),
    (Shakespeare_Tragedy, Andersen, "Shakespeare_Tragedy", "Andersen"),
    (Shakespeare_Tragedy, Tragedy, "Shakespeare_Tragedy", "Tragedy"),
    (Shakespeare_Tragedy, Comedy, "Shakespeare_Tragedy", "Comedy"),
    (Shakespeare_Tragedy, Uncategory, "Shakespeare_Tragedy", "Uncategory")
]

for a, b, c, d in relations:
    is_relation(a, b, c, d, "subset")
    is_relation(a, b, c, d, "superset")
    is_relation(a, b, c, d, "disjoint")

#Ex 7
print("Ex 7:")
Work = Andersen_Comedy | Shakespeare_Tragedy | Shakespeare | Andersen | Tragedy | Comedy | Uncategory
print(Work)
#Ex 8
print("Ex 8:")
Author ={"Andersen", "Shakespeare", "Unknown"}
print(Author)

#Ex 9
print("Ex 9:")
Author_Of = dict.fromkeys(Work, 'Unknown')
for key in Author_Of:
  if key in Shakespeare:
    Author_Of[key] = 'Shakespeare'
  if key in Andersen:
    Author_Of[key] = 'Andersen'
print(Author_Of)
print(Author_Of['Hamlet'])

#Ex 10
print("Ex 10: ")
Writen_By = {}
for work, author in Author_Of.items():
    if author not in Writen_By:
        Writen_By[author] = [work]
    else:
        Writen_By[author].append(work)

print(Writen_By)

#Ex 11
print("Ex 11: ")
Work_Count = {}
for work in Author_Of.values():
    if work not in Work_Count:
        Work_Count[work] = 1
    else:
        Work_Count[work] += 1

print(Work_Count)


content = """In the span of humanity, writing are what enabled humans to pass on many
knowledge to their next generation. Via writing, the art of telling stories; both
fictional and real; evolved and became a huge part of humanity culture. Among
them, there are stories that transcend languages, culture and history to reach
people far away both in spaces and times. Some prominent examples are the
works of Shakespeare, Andersen, Homer,...
1. Han Christian Andersen is famous for fairy tales such as: "The Emperor’s
New Clothes", "The Little Mermaid", "The Little Match Girl", "The Snow
Queen". Create a set in Python named Andersen and put his fairy tales’
names as elements.
2. Shakespeare is mostly famous for his tragedies such as: "Romeo and
Juliet", "Hamlet", "King Lear", "Macbeth". Meanwhile, he also wrote
comedies such as:"A Midsummer Night’s Dream"and "A Comedy of
Errors". Create a set in Python named Shakespeare and put his plays’
names as elements.
3. Given the tragedies such as: "Medea", "Octavia", "Oedipus",
"Ur-Hamlet". Comedies such as: "The Three Musketeer", "The Clouds".
Meanwhile there are some stories that is hard to put in either comedies
or tragedies such as: "Don Quixote", "Rapunzel", "Cinderella". Create 3
sets named Tragedy, Comedy and Uncategory then put the above works’,
included Andersen and Shakespeare’s works, names in the right
categories.
4. Create a set named Shakespeare_Tragedy by taking the difference of 2
related sets
5. Create a set named Andersen_Comedy by taking the intersection of 2
related sets
6. Determine the relationship of Andersen_Comedy and
Shakespeare_Tragedy with Shakespeare, Andersen, Tragedy, Comedy,
and Uncategory set. The relations needed to be test is: issubset,
issuperset, isdisjoint.
7. Create a set named Work by combine all the above set.
8. Create a set named Author taking authors’ names and ’Unknown’ as it’s
elements.
9. Using python Dict named Author_Of to represent the relation between
Work and Author. Which mean, print(Author_Of[’Hamlet’]) should print
Shakespeare.
10. Using python Dict named Writen_By to represent the invert relation of
Author_Of.
11. Using python Dict named Work_Count to count how many sets each Work
appeared.
12. Within the content of Exercise section count how many words are in this
section of the Lab.
13. Count how many times each words appeared and sorted the word by
number of times they appeared descending."""

def count_word_content(content):
    count = 0
    for word in content.split(" "):
        count += 1
    return count

def cont_work_appear(content):
    words = set(content.split(" "))
    result = OrderedDict()
    for w in words:
        count = 0
        for ch in content.split(" "):
            if w == ch:
                count += 1
        result[w] = count        
    order_result = dict(sorted(result.items(), key=lambda item: item[1]))
    return order_result


#Ex 12
print("Ex 12: ")
print(count_word_content(content))

#Ex 13
print("Ex 13: ")
print(cont_work_appear(content))
