import os

frontend_files = {
    "frontend/App.js": """import React from 'react';
import { NavigationContainer } from '@react-navigation/native';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
import DashboardScreen from './src/screens/DashboardScreen';
import GoalScreen from './src/screens/GoalScreen';
import SimulatorScreen from './src/screens/SimulatorScreen';

const Tab = createBottomTabNavigator();

export default function App() {
  return (
    <NavigationContainer>
      <Tab.Navigator
        screenOptions={{
          headerShown: false,
          tabBarActiveTintColor: '#2E86DE',
          tabBarInactiveTintColor: 'gray',
        }}
      >
        <Tab.Screen name="Dashboard" component={DashboardScreen} />
        <Tab.Screen name="Goals" component={GoalScreen} />
        <Tab.Screen name="Simulator" component={SimulatorScreen} />
      </Tab.Navigator>
    </NavigationContainer>
  );
}
""",
    "frontend/src/screens/DashboardScreen.js": """import React, { useState, useEffect } from 'react';
import { View, Text, StyleSheet, ScrollView } from 'react-native';
import api from '../services/api';

export default function DashboardScreen() {
  const [healthScore, setHealthScore] = useState(85);

  useEffect(() => {
    api.get('/health/score').then(res => setHealthScore(res.data.score)).catch(err => console.error(err));
  }, []);

  return (
    <ScrollView style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>Pay Tracker</Text>
      </View>
      <View style={styles.scoreCard}>
        <Text style={styles.scoreTitle}>Financial Health Score</Text>
        <Text style={styles.scoreValue}>{healthScore}/100</Text>
      </View>
      <View style={styles.summaryCard}>
        <Text>Income: ₹50,000</Text>
        <Text>Expenses: ₹30,000</Text>
        <Text>Savings: ₹20,000</Text>
      </View>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#F5F7FA', padding: 20 },
  header: { marginTop: 40, marginBottom: 20 },
  title: { fontSize: 24, fontWeight: 'bold', color: '#2E86DE' },
  scoreCard: { backgroundColor: '#1ABC9C', padding: 20, borderRadius: 10, marginBottom: 20 },
  scoreTitle: { color: 'white', fontSize: 16 },
  scoreValue: { color: 'white', fontSize: 32, fontWeight: 'bold' },
  summaryCard: { backgroundColor: 'white', padding: 20, borderRadius: 10 }
});
""",
    "frontend/src/screens/GoalScreen.js": """import React from 'react';
import { View, Text, StyleSheet } from 'react-native';

export default function GoalScreen() {
  return (
    <View style={styles.container}>
      <Text style={styles.title}>Goals</Text>
      <View style={styles.card}>
        <Text>Buy Bike (₹1,20,000)</Text>
        <Text>Progress: 30%</Text>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#F5F7FA', padding: 20, paddingTop: 60 },
  title: { fontSize: 24, fontWeight: 'bold', color: '#2E86DE', marginBottom: 20 },
  card: { backgroundColor: 'white', padding: 20, borderRadius: 10, shadowColor: '#000', shadowOpacity: 0.1 }
});
""",
    "frontend/src/screens/SimulatorScreen.js": """import React from 'react';
import { View, Text, StyleSheet } from 'react-native';

export default function SimulatorScreen() {
  return (
    <View style={styles.container}>
      <Text style={styles.title}>What-If Simulator</Text>
      <View style={styles.card}>
        <Text>If you buy: Laptop (₹60,000)</Text>
        <Text style={{color: 'red', marginTop: 10}}>High Risk: Defers goal by 4 months</Text>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#F5F7FA', padding: 20, paddingTop: 60 },
  title: { fontSize: 24, fontWeight: 'bold', color: '#2E86DE', marginBottom: 20 },
  card: { backgroundColor: 'white', padding: 20, borderRadius: 10, shadowColor: '#000', shadowOpacity: 0.1 }
});
"""
}

for path, content in frontend_files.items():
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w") as f:
        f.write(content)

print("Frontend scaffold complete!")
