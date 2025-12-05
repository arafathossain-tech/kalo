# Nutriflow Frontend - Flutter

Beautiful, production-ready Flutter app for health super-app with Riverpod state management.

## 🔧 Setup Instructions

### Prerequisites
- Flutter 3.13 or higher
- Dart 3.1 or higher
- Android Studio or Xcode (for emulator)
- Backend running on http://localhost:8000

### Step 1: Verify Flutter Installation
```bash
flutter --version
flutter doctor
```

### Step 2: Get Dependencies
```bash
cd frontend
flutter pub get
```

### Step 3: Update Backend URL (if needed)

Edit `lib/services/api_service.dart`:
```dart
final String baseUrl = 'http://localhost:8000/api';  // Change if backend on different host
```

**For Android Emulator**: Use `10.0.2.2` instead of `localhost`:
```dart
final String baseUrl = 'http://10.0.2.2:8000/api';
```

### Step 4: Run on Emulator/Device

#### Android:
```bash
# Start emulator first, or connect device
flutter run
```

#### iOS:
```bash
cd ios
pod install
cd ..
flutter run
```

## 🏠 App Structure

### Screens (Navigation)
1. **Home** - Dashboard with quick actions
2. **Recipes** - View, create, import recipes
3. **Planner** - Weekly meal planning interface
4. **Grocery** - Shopping list with checkboxes
5. **Workouts** - Exercise logging
6. **Profile** - User info and settings

### Key Files

```
lib/
├── main.dart                    # App entry, theme setup
├── models/models.dart           # Dart classes (User, Recipe, etc.)
├── services/
│   └── api_service.dart        # HTTP client with Dio
├── providers/
│   └── auth_provider.dart      # Auth state with Riverpod
├── screens/
│   ├── home_screen.dart        # Main navigation
│   ├── auth/
│   │   ├── login_screen.dart
│   │   └── register_screen.dart
│   ├── recipes/recipes_screen.dart
│   ├── planner/planner_screen.dart
│   ├── grocery/grocery_screen.dart
│   ├── workouts/workouts_screen.dart
│   └── profile/profile_screen.dart
└── widgets/                    # Reusable UI components
```

## 🎨 UI/UX Features

### Built-in Components
- Bottom navigation bar for 6 main sections
- Material 3 design
- Login/Register forms with validation
- User authentication flow
- JWT token management

### TODO Items for Enhancement
- [ ] Recipe cards with images
- [ ] Search and filter recipes
- [ ] Drag-and-drop meal planning
- [ ] Animated transitions
- [ ] Dark mode support
- [ ] Notifications for meal reminders
- [ ] Charts for nutrition tracking

## 🔐 Authentication Flow

### Login
1. User enters email/password
2. Sends to `POST /api/auth/login`
3. Backend returns JWT token + user info
4. Token saved to SharedPreferences
5. App navigates to HomeScreen

### Register
1. User fills registration form
2. Sends to `POST /api/auth/register`
3. User auto-logged in with returned token
4. Navigates to HomeScreen

### Protected Requests
All API calls automatically include JWT token:
```dart
// Interceptor automatically adds:
headers['Authorization'] = 'Bearer $token';
```

## 📝 API Integration

### Making Requests

#### Get Recipes
```dart
final apiService = ref.watch(apiServiceProvider);
final recipes = await apiService.getRecipes();
```

#### Create Recipe
```dart
final recipe = await apiService.createRecipe(
  title: 'Buddha Bowl',
  ingredients: [
    {'name': 'Quinoa', 'quantity': 1, 'unit': 'cup'}
  ],
  steps: ['Cook quinoa', 'Assemble bowl'],
);
```

#### Import from Video
```dart
final recipe = await apiService.importRecipeFromVideo(
  videoUrl: 'https://tiktok.com/...',
  sourceType: 'tiktok',
);
```

#### Log Workout
```dart
final workout = await apiService.logWorkout(
  exerciseName: 'Bench Press',
  sets: 4,
  reps: 8,
  weight: 185,
  weightUnit: 'lbs',
);
```

## 🧩 State Management (Riverpod)

### Auth Provider
```dart
final authProvider = StateNotifierProvider<AuthNotifier, AuthState>((ref) {
  final apiService = ref.watch(apiServiceProvider);
  return AuthNotifier(apiService);
});

// Usage in widgets:
final authState = ref.watch(authProvider);
if (authState.isAuthenticated) {
  print(authState.user?.name);
}

// Trigger login:
ref.read(authProvider.notifier).login(
  email: 'user@example.com',
  password: 'password',
);
```

### Creating New Providers
```dart
final recipesProvider = FutureProvider<List<Recipe>>((ref) async {
  final apiService = ref.watch(apiServiceProvider);
  return apiService.getRecipes();
});

// Usage:
final recipesAsync = ref.watch(recipesProvider);
recipesAsync.when(
  loading: () => const CircularProgressIndicator(),
  error: (err, stack) => Text('Error: $err'),
  data: (recipes) => ListView(
    children: recipes.map((r) => Text(r.title)).toList(),
  ),
);
```

## 📱 Screen Implementation Guide

### Adding New Screen

1. **Create screen file**
```dart
// lib/screens/my_feature/my_screen.dart
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

class MyScreen extends ConsumerWidget {
  const MyScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return Scaffold(
      appBar: AppBar(title: const Text('My Feature')),
      body: Center(child: const Text('Coming soon')),
    );
  }
}
```

2. **Add to navigation**
```dart
// lib/screens/home_screen.dart
final List<Widget> _screens = const [
  HomeTabScreen(),
  MyScreen(),  // Add here
  // ... other screens
];
```

3. **Add navigation item**
```dart
NavigationDestination(
  icon: const Icon(Icons.my_icon),
  label: 'My Feature',
),
```

## 🎯 Common Tasks

### Display List of Recipes
```dart
class RecipesList extends ConsumerWidget {
  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final recipesAsync = ref.watch(recipesProvider);
    
    return recipesAsync.when(
      loading: () => const Center(child: CircularProgressIndicator()),
      error: (error, stack) => Center(child: Text('Error: $error')),
      data: (recipes) => ListView.builder(
        itemCount: recipes.length,
        itemBuilder: (context, index) {
          final recipe = recipes[index];
          return ListTile(
            title: Text(recipe.title),
            subtitle: Text('${recipe.calories} kcal'),
          );
        },
      ),
    );
  }
}
```

### Handle Form Submission
```dart
class MyForm extends ConsumerStatefulWidget {
  @override
  ConsumerState<MyForm> createState() => _MyFormState();
}

class _MyFormState extends ConsumerState<MyForm> {
  final _formKey = GlobalKey<FormState>();
  late TextEditingController _controller;

  @override
  void initState() {
    super.initState();
    _controller = TextEditingController();
  }

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  void _submit() {
    if (_formKey.currentState!.validate()) {
      // Call API
      ref.read(apiServiceProvider).createRecipe(
        title: _controller.text,
        // ... other fields
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    return Form(
      key: _formKey,
      child: Column(
        children: [
          TextFormField(
            controller: _controller,
            validator: (value) =>
                (value?.isEmpty ?? true) ? 'Required' : null,
          ),
          ElevatedButton(
            onPressed: _submit,
            child: const Text('Submit'),
          ),
        ],
      ),
    );
  }
}
```

### Show Error/Success Messages
```dart
ScaffoldMessenger.of(context).showSnackBar(
  SnackBar(
    content: const Text('Success!'),
    backgroundColor: Colors.green,
    duration: const Duration(seconds: 2),
  ),
);
```

## 🧪 Testing

### Test Login Flow
1. Start app
2. Tap "Sign up" → Create account
3. Receive auth token
4. Should navigate to home screen
5. Token saved to device storage

### Test Recipe Creation
1. Go to Recipes tab
2. Tap "Add Recipe"
3. Fill form and submit
4. Recipe appears in list

## 🚀 Building for Production

### Android
```bash
# Build APK
flutter build apk --release

# Build App Bundle (for Google Play)
flutter build appbundle --release
```

Output: `build/app/outputs/flutter-app.apk`

### iOS
```bash
# Build IPA
flutter build ios --release

# Build for App Store
open ios/Runner.xcworkspace
# Use Xcode to upload to App Store Connect
```

## 📊 Performance Tips

- Use `const` constructors wherever possible
- Implement pagination for long lists
- Cache API responses
- Use `ListView.builder` instead of `ListView`
- Lazy-load images
- Profile with DevTools: `flutter pub global run devtools`

## 🐛 Troubleshooting

### Build Fails - Dependency Issues
```bash
flutter clean
flutter pub get
flutter pub upgrade
flutter run
```

### Can't Connect to Backend
```
Error: Connection refused (os error: 111, errno: 111)

Fix:
1. Verify backend running: curl http://localhost:8000/health
2. Check URL in api_service.dart
3. For Android emulator: use 10.0.2.2 not localhost
4. Check firewall settings
```

### State Not Updating
```dart
// Use ref.refresh to force reload:
ref.refresh(recipesProvider);

// Or use ref.invalidate:
ref.invalidate(recipesProvider);
```

### Flutter/Dart Errors
```bash
# Check for issues
flutter analyze

# Format code
dart format .

# Run tests
flutter test
```

## 📚 Resources

- [Flutter Documentation](https://flutter.dev/docs)
- [Riverpod Guide](https://riverpod.dev/)
- [Dio HTTP Client](https://github.com/flutterchina/dio)
- [Material Design](https://material.io/design)
- [Dart Language](https://dart.dev/)

## 🎯 Next Implementation Priorities

1. **Implement Recipe Creation Form**
   - Title, ingredients, steps
   - Calories and macros
   - Save to backend

2. **Add Video Import**
   - Paste TikTok/Instagram URL
   - Show extracted recipe preview
   - Allow editing before save

3. **Implement Meal Planner**
   - Weekly calendar view
   - Drag recipes to days
   - Show daily nutrition totals

4. **Add Grocery List**
   - Display generated list
   - Add checkboxes
   - Calculate total cost (future)

5. **Workout Logging**
   - Form for exercise details
   - Display history
   - Add progress tracking

## 📞 Common Questions

**Q: How do I add a new API endpoint?**
A: Create method in `ApiService`, add Riverpod provider, use in widget

**Q: How do I persist user data?**
A: Use `SharedPreferences` or add Hive for complex data

**Q: How do I add images?**
A: Add to `assets/images/`, update `pubspec.yaml`, use `Image.asset()`

**Q: How do I update the theme?**
A: Edit `main.dart` in `_buildTheme()` method

---

**Happy coding! 🚀**
