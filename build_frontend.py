import os

base_dir = r"d:\Project DT\frontend"

files = {
    "src/styles/theme.js": """export const COLORS = {
  primary: '#2E86DE', // Primary Blue
  purple: '#9B59B6',
  green: '#1ABC9C',
  orange: '#F39C12',
  background: '#F5F7FA',
  card: '#FFFFFF',
  text: '#2C3E50',
  textLight: '#7F8C8D',
  danger: '#E74C3C'
};

export const SHADOWS = {
  soft: {
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 4 },
    shadowOpacity: 0.05,
    shadowRadius: 10,
    elevation: 5,
  }
};

export const TYPOGRAPHY = {
  header: { fontSize: 28, fontWeight: 'bold', color: COLORS.text },
  title: { fontSize: 20, fontWeight: '600', color: COLORS.text },
  subtitle: { fontSize: 16, color: COLORS.textLight },
  body: { fontSize: 14, color: COLORS.text }
};
""",
    "App.js": """import React from 'react';
import { NavigationContainer } from '@react-navigation/native';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
import DashboardScreen from './src/screens/DashboardScreen';
import ExpensesScreen from './src/screens/ExpensesScreen';
import AnalyticsScreen from './src/screens/AnalyticsScreen';
import GoalsScreen from './src/screens/GoalsScreen';
import ProfileScreen from './src/screens/ProfileScreen';
import { COLORS } from './src/styles/theme';

const Tab = createBottomTabNavigator();

export default function App() {
  return (
    <NavigationContainer>
      <Tab.Navigator
        screenOptions={{
          headerShown: false,
          tabBarActiveTintColor: COLORS.primary,
          tabBarInactiveTintColor: COLORS.textLight,
          tabBarStyle: {
            backgroundColor: COLORS.card,
            borderTopWidth: 0,
            elevation: 10,
            shadowColor: '#000',
            shadowOpacity: 0.05,
            shadowOffset: { width: 0, height: -5 },
            height: 60,
            paddingBottom: 5,
            paddingTop: 5
          }
        }}
      >
        <Tab.Screen name="Home" component={DashboardScreen} />
        <Tab.Screen name="Expenses" component={ExpensesScreen} />
        <Tab.Screen name="Analytics" component={AnalyticsScreen} />
        <Tab.Screen name="Goals" component={GoalsScreen} />
        <Tab.Screen name="Profile" component={ProfileScreen} />
      </Tab.Navigator>
    </NavigationContainer>
  );
}
""",
    "src/services/api.js": """import axios from 'axios';
import AsyncStorage from '@react-native-async-storage/async-storage';

const BASE_URL = 'http://10.0.2.2:5000/api'; // Android emulator localhost

const api = axios.create({
  baseURL: BASE_URL,
  timeout: 5000
});

// Wrapper to handle offline fallback gracefully
export const fetchData = async (endpoint, fallbackKey) => {
  try {
    const response = await api.get(endpoint);
    await AsyncStorage.setItem(fallbackKey, JSON.stringify(response.data));
    return response.data;
  } catch (error) {
    console.log(`Backend unreachable for ${endpoint}, falling back to AsyncStorage.`);
    const cached = await AsyncStorage.getItem(fallbackKey);
    return cached ? JSON.parse(cached) : null;
  }
};

export const postData = async (endpoint, payload, fallbackKey) => {
  try {
    const response = await api.post(endpoint, payload);
    return response.data;
  } catch (error) {
    console.log(`Backend unreachable for POST ${endpoint}, attempting local update`);
    if (fallbackKey) {
        const cached = await AsyncStorage.getItem(fallbackKey);
        let list = cached ? JSON.parse(cached) : [];
        list.push({ id: Date.now(), ...payload });
        await AsyncStorage.setItem(fallbackKey, JSON.stringify(list));
    }
    return { offline: true, ...payload };
  }
};

export default api;
""",
    "src/screens/DashboardScreen.js": """import React, { useState, useEffect } from 'react';
import { View, Text, StyleSheet, ScrollView, RefreshControl } from 'react-native';
import { LinearGradient } from 'expo-linear-gradient';
import { COLORS, SHADOWS, TYPOGRAPHY } from '../styles/theme';
import { fetchData } from '../services/api';

export default function DashboardScreen() {
  const [data, setData] = useState({
    account_balance: 0, monthly_income: 0, monthly_expenses: 0, savings: 0,
    financial_health_score: 0, suggestions: []
  });
  const [schemes, setSchemes] = useState([]);
  const [refreshing, setRefreshing] = useState(false);

  const loadDashboard = async () => {
    setRefreshing(true);
    const dashData = await fetchData('/dashboard/summary?user_id=1', '@dashboard_data');
    if (dashData) setData(dashData);
    const schemeData = await fetchData('/schemes/', '@schemes_data');
    if (schemeData) setSchemes(schemeData);
    setRefreshing(false);
  };

  useEffect(() => { loadDashboard(); }, []);

  return (
    <ScrollView style={styles.container} refreshControl={<RefreshControl refreshing={refreshing} onRefresh={loadDashboard} />}>
      <View style={styles.header}>
        <Text style={TYPOGRAPHY.header}>Hi, User 👋</Text>
        <Text style={TYPOGRAPHY.subtitle}>{new Date().toDateString()}</Text>
      </View>

      <LinearGradient colors={[COLORS.primary, '#54A0FF']} style={[styles.mainCard, SHADOWS.soft]}>
        <Text style={styles.cardLabel}>Account Balance</Text>
        <Text style={styles.amountText}>₹{data.account_balance}</Text>
        <View style={styles.row}>
          <View style={styles.subItem}>
             <Text style={styles.subLabel}>Income</Text>
             <Text style={styles.subValue}>₹{data.monthly_income}</Text>
          </View>
          <View style={styles.subItem}>
             <Text style={styles.subLabel}>Expenses</Text>
             <Text style={styles.subValue}>₹{data.monthly_expenses}</Text>
          </View>
        </View>
      </LinearGradient>

      <View style={[styles.healthCard, SHADOWS.soft]}>
        <Text style={TYPOGRAPHY.title}>Financial Health Score</Text>
        <View style={styles.scoreCircle}>
           <Text style={styles.scoreText}>{data.financial_health_score}</Text>
        </View>
        {data.suggestions?.map((s, i) => (
            <Text key={i} style={styles.suggestionText}>💡 {s}</Text>
        ))}
      </View>

      <Text style={[TYPOGRAPHY.title, {marginBottom: 10}]}>Recommended Bank Schemes</Text>
      {schemes?.map((s, i) => (
         <View key={i} style={[styles.schemeCard, SHADOWS.soft]}>
            <Text style={{fontWeight: 'bold', fontSize: 16}}>{s.name} ({s.interest_rate}%)</Text>
            <Text style={{color: COLORS.textLight}}>{s.description}</Text>
            <Text style={{color: COLORS.green, marginTop: 5}}>Min Inv: ₹{s.min_investment}</Text>
         </View>
      ))}
      <View style={{height: 30}} />
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: COLORS.background, padding: 20 },
  header: { marginTop: 40, marginBottom: 20 },
  mainCard: { padding: 20, borderRadius: 20, marginBottom: 20 },
  cardLabel: { color: 'rgba(255,255,255,0.8)', fontSize: 16 },
  amountText: { color: '#FFF', fontSize: 36, fontWeight: 'bold', marginVertical: 10 },
  row: { flexDirection: 'row', justifyContent: 'space-between', marginTop: 10 },
  subItem: { backgroundColor: 'rgba(255,255,255,0.2)', padding: 10, borderRadius: 10, flex: 0.48 },
  subLabel: { color: 'rgba(255,255,255,0.8)', fontSize: 12 },
  subValue: { color: '#FFF', fontSize: 16, fontWeight: 'bold' },
  healthCard: { backgroundColor: COLORS.card, padding: 20, borderRadius: 15, marginBottom: 20, alignItems: 'center' },
  scoreCircle: { width: 100, height: 100, borderRadius: 50, borderWidth: 8, borderColor: COLORS.green, justifyContent: 'center', alignItems: 'center', marginVertical: 15 },
  scoreText: { fontSize: 28, fontWeight: 'bold', color: COLORS.green },
  suggestionText: { color: COLORS.textLight, marginTop: 5, textAlign: 'center' },
  schemeCard: { backgroundColor: COLORS.card, padding: 15, borderRadius: 15, marginBottom: 10, borderLeftWidth: 5, borderLeftColor: COLORS.purple }
});
""",
    "src/screens/ExpensesScreen.js": """import React, { useState, useEffect } from 'react';
import { View, Text, StyleSheet, FlatList, TouchableOpacity, TextInput } from 'react-native';
import { COLORS, SHADOWS, TYPOGRAPHY } from '../styles/theme';
import { fetchData, postData } from '../services/api';

export default function ExpensesScreen() {
  const [expenses, setExpenses] = useState([]);
  const [amount, setAmount] = useState('');
  const [cat, setCat] = useState('Food');

  const loadExt = async () => {
    const data = await fetchData('/expenses?user_id=1', '@expenses_data');
    if (data) setExpenses(data);
  };

  useEffect(() => { loadExt(); }, []);

  const handleAdd = async () => {
    if (!amount) return;
    await postData('/expenses/', { user_id: 1, category: cat, amount: parseFloat(amount), note: 'Mobile Entry' }, '@expenses_data');
    setAmount('');
    loadExt();
  };

  return (
    <View style={styles.container}>
      <Text style={[TYPOGRAPHY.header, {marginTop: 40, marginBottom: 20}]}>Expenses</Text>
      
      <View style={[styles.addCard, SHADOWS.soft]}>
         <Text style={TYPOGRAPHY.title}>Add Expense</Text>
         <View style={{flexDirection: 'row', marginTop: 15, alignItems: 'center'}}>
            <TextInput style={styles.input} placeholder="Amount (e.g. 500)" value={amount} onChangeText={setAmount} keyboardType="numeric" />
            <TouchableOpacity style={styles.btn} onPress={handleAdd}>
               <Text style={{color: '#FFF', fontWeight: 'bold'}}>Add</Text>
            </TouchableOpacity>
         </View>
      </View>

      <FlatList 
         data={expenses} 
         keyExtractor={(item) => item.id.toString()}
         renderItem={({item}) => (
           <View style={[styles.expenseItem, SHADOWS.soft]}>
             <View>
                <Text style={{fontWeight: 'bold', fontSize: 16}}>{item.category}</Text>
                <Text style={{color: COLORS.textLight, fontSize: 12}}>{item.note || 'No notes'}</Text>
             </View>
             <Text style={{color: COLORS.danger, fontWeight: 'bold'}}>₹{item.amount}</Text>
           </View>
         )}
      />
    </View>
  );
}
const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: COLORS.background, padding: 20 },
  addCard: { backgroundColor: COLORS.card, padding: 20, borderRadius: 15, marginBottom: 20 },
  input: { flex: 1, borderWidth: 1, borderColor: '#EEE', borderRadius: 10, padding: 10, marginRight: 10 },
  btn: { backgroundColor: COLORS.primary, padding: 12, borderRadius: 10 },
  expenseItem: { backgroundColor: COLORS.card, padding: 15, borderRadius: 10, marginBottom: 10, flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center' }
});
""",
    "src/screens/AnalyticsScreen.js": """import React, { useState, useEffect } from 'react';
import { View, Text, StyleSheet, ScrollView } from 'react-native';
import { COLORS, SHADOWS, TYPOGRAPHY } from '../styles/theme';
import { fetchData } from '../services/api';
import { VictoryLine, VictoryChart, VictoryTheme, VictoryAxis } from 'victory-native';

export default function AnalyticsScreen() {
  const [trend, setTrend] = useState([]);
  const [growth, setGrowth] = useState([]);

  useEffect(() => {
    fetchData('/analytics/spending-trend', '@trend_data').then(res => res && setTrend(res.map((r, i) => ({x: r.month, y: r.amount}))));
    fetchData('/analytics/savings-growth', '@growth_data').then(res => res && setGrowth(res.map((r, i) => ({x: r.month, y: r.amount}))));
  }, []);

  return (
    <ScrollView style={styles.container}>
      <Text style={[TYPOGRAPHY.header, {marginTop: 40, marginBottom: 20}]}>Analytics</Text>

      <View style={[styles.chartCard, SHADOWS.soft]}>
         <Text style={TYPOGRAPHY.title}>Spending Trend</Text>
         {trend.length > 0 && (
            <View pointerEvents="none">
            <VictoryChart theme={VictoryTheme.material} height={250}>
               <VictoryLine data={trend} style={{ data: { stroke: COLORS.danger, strokeWidth: 3 } }} />
               <VictoryAxis />
            </VictoryChart>
            </View>
         )}
      </View>

      <View style={[styles.chartCard, SHADOWS.soft]}>
         <Text style={TYPOGRAPHY.title}>Savings Growth</Text>
         {growth.length > 0 && (
            <View pointerEvents="none">
            <VictoryChart theme={VictoryTheme.material} height={250}>
               <VictoryLine data={growth} style={{ data: { stroke: COLORS.green, strokeWidth: 3 } }} />
            </VictoryChart>
            </View>
         )}
      </View>
      <View style={{height: 30}} />
    </ScrollView>
  );
}
const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: COLORS.background, padding: 20 },
  chartCard: { backgroundColor: COLORS.card, padding: 15, borderRadius: 15, marginBottom: 20, alignItems: 'center' }
});
""",
    "src/screens/GoalsScreen.js": """import React, { useState, useEffect } from 'react';
import { View, Text, StyleSheet, ScrollView } from 'react-native';
import { COLORS, SHADOWS, TYPOGRAPHY } from '../styles/theme';
import { fetchData } from '../services/api';

export default function GoalsScreen() {
  const [goals, setGoals] = useState([]);

  useEffect(() => {
    fetchData('/goals?user_id=1', '@goals_data').then(res => res && setGoals(res));
  }, []);

  return (
    <ScrollView style={styles.container}>
      <Text style={[TYPOGRAPHY.header, {marginTop: 40, marginBottom: 20}]}>Financial Goals</Text>
      
      {goals.map((g, i) => (
         <View key={i} style={[styles.card, SHADOWS.soft]}>
            <Text style={TYPOGRAPHY.title}>{g.goal_name}</Text>
            <Text style={{color: COLORS.textLight}}>Target: ₹{g.target_amount}</Text>
            
            <View style={styles.progressContainer}>
               <View style={[styles.progressBar, { width: `${g.progress_percentage}%` }]} />
            </View>
            <Text style={{textAlign: 'right', color: COLORS.primary, marginTop: 5, fontWeight: 'bold'}}>{g.progress_percentage}%</Text>
         </View>
      ))}
      {goals.length === 0 && <Text>No active goals. Add some in the backend!</Text>}
    </ScrollView>
  );
}
const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: COLORS.background, padding: 20 },
  card: { backgroundColor: COLORS.card, padding: 20, borderRadius: 15, marginBottom: 20 },
  progressContainer: { height: 10, backgroundColor: '#EEE', borderRadius: 5, marginTop: 15, overflow: 'hidden' },
  progressBar: { height: '100%', backgroundColor: COLORS.orange }
});
""",
    "src/screens/ProfileScreen.js": """import React, { useState, useEffect } from 'react';
import { View, Text, StyleSheet } from 'react-native';
import { COLORS, SHADOWS, TYPOGRAPHY } from '../styles/theme';
import { fetchData } from '../services/api';

export default function ProfileScreen() {
  const [profile, setProfile] = useState({});

  useEffect(() => {
    fetchData('/profile?user_id=1', '@profile_data').then(res => res && setProfile(res));
  }, []);

  return (
    <View style={styles.container}>
       <View style={styles.headerArea}>
           <View style={styles.avatar} />
           <Text style={TYPOGRAPHY.header}>{profile.name || "John Doe"}</Text>
           <Text style={TYPOGRAPHY.subtitle}>{profile.email || "john@example.com"}</Text>
       </View>

       <View style={[styles.infoCard, SHADOWS.soft]}>
          <Text style={TYPOGRAPHY.title}>Financial Overview</Text>
          <View style={styles.row}><Text>Monthly Income:</Text><Text style={{fontWeight: 'bold'}}>₹{profile.income || 50000}</Text></View>
          <View style={styles.row}><Text>Life Stage:</Text><Text style={{fontWeight: 'bold', color: COLORS.purple}}>{profile.life_stage || "Working Professional"}</Text></View>
       </View>
    </View>
  );
}
const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: COLORS.background },
  headerArea: { alignItems: 'center', backgroundColor: COLORS.primary, paddingTop: 80, paddingBottom: 40, borderBottomLeftRadius: 30, borderBottomRightRadius: 30 },
  avatar: { width: 100, height: 100, backgroundColor: '#FFF', borderRadius: 50, marginBottom: 15 },
  infoCard: { backgroundColor: COLORS.card, padding: 20, borderRadius: 15, margin: 20 },
  row: { flexDirection: 'row', justifyContent: 'space-between', marginVertical: 10 }
});
"""
}

for path, content in files.items():
    full_path = os.path.join(base_dir, path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)

print("Frontend React Native build complete!")
