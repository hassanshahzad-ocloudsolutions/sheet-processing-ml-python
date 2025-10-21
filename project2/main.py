import pandas as pd 
from sklearn.tree import DecisionTreeClassifier,export_graphviz
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

'''Machine Learning Basics'''
'''In ML input data must be a data frame where output data must be series.'''

#we will use decision tree classifier here
def machine_learning1(file):

    #loading data
    music_data = pd.read_csv(file)

    #spliting data into input and output
    input_data = music_data.drop(columns=["genre"])
    output_data = music_data["genre"]
    
    #training the model
    model = DecisionTreeClassifier()
    model.fit(input_data,output_data)

    #making predictions using our model
    predictions = model.predict([[21,1], [22,0]])
    print(predictions)


def machine_learning2(file):
    #here we split our data into training and testing data

     #loading data
    music_data = pd.read_csv(file)

    #spliting data into input and output
    input_data = music_data.drop(columns=["genre"])
    output_data = music_data["genre"]
    x_train, x_test, y_train, y_test = train_test_split(input_data,output_data,test_size=0.2) #randomly splits data
    
    #train model
    model = DecisionTreeClassifier()
    model.fit(x_train, y_train)

    #storing our model so we don't need to train model again and again
    joblib.dump(model, 'music_recommender.joblib')

    predictions = model.predict(x_test)

    #measuring accuracy of our model on testing data, comparing the output from testing data with output our model gave
    accuracy = accuracy_score(y_test, predictions)
    print(accuracy)

#we load our already trained stored model
def machine_learning3():
    model = joblib.load('music_recommender.joblib')
    predictions = model.predict([[21,1]])
    print(predictions)

def tree_visualizer(file):
     #loading data
    music_data = pd.read_csv(file)

    #spliting data into input and output
    input_data = music_data.drop(columns=["genre"])
    output_data = music_data["genre"]
    
    #training the model
    model = DecisionTreeClassifier()
    model.fit(input_data,output_data)

    #generating tree

    export_graphviz(model, out_file='music_recommender_tree.dot',
                         feature_names=['age','gender'],
                         class_names=sorted(output_data.unique()),
                         label="all",
                         rounded=True,
                         filled= True)




#machine_learning1("./data/music.csv")
#machine_learning2("./data/music.csv")
#machine_learning3()

tree_visualizer("./data/music.csv")
     