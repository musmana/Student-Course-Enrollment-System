class CourseEnrollmentSystem:
    def __init__(self):
        # Available courses as a frozen set (immutable)
        self.available_courses = {
            'Mathematics',
            'Computer Science', 
            'Physics',
            'Chemistry',
            'Biology',
            'English Literature',
            'History',
            'Art and Design',
            'Economics',
            'Psychology'
        }
        
        # Student's enrolled courses
        self.student_courses = set()
        
        # Course descriptions
        self.course_descriptions = {
            'Mathematics': 'Study of numbers, quantities, shapes, and patterns.',
            'Computer Science': 'Fundamentals of programming and algorithms.',
            'Physics': 'Study of matter, energy, and the fundamental forces of nature.',
            'Chemistry': 'Science of substances and their interactions.',
            'Biology': 'Study of living organisms and life processes.',
            'English Literature': 'Analysis of literary works and critical thinking.',
            'History': 'Study of past events and human civilizations.',
            'Art and Design': 'Creative expression through various media.',
            'Economics': 'Study of production, distribution, and consumption of goods.',
            'Psychology': 'Scientific study of human behavior and mental processes.'
        }
    
    def display_available_courses(self):
        """Display all available courses"""
        print("\n" + "="*50)
        print("           AVAILABLE COURSES")
        print("="*50)
        
        print(f"📚 Total courses available: {len(self.available_courses)}")
        print("\nCourse List:")
        print("-" * 40)
        
        for i, course in enumerate(sorted(self.available_courses), 1):
            print(f"{i:2d}. {course}")
            print(f"    📖 {self.course_descriptions[course]}")
        
        print("-" * 40)
    
    def enroll_in_course(self):
        """Enroll in a single course"""
        print("\n" + "="*50)
        print("           ENROLL IN COURSE")
        print("="*50)
        
        if not self.available_courses:
            print("❌ No courses available for enrollment!")
            return
        
        course_name = input("Enter course name to enroll: ").strip().title()
        
        # Check if course exists
        if course_name not in self.available_courses:
            print(f"❌ Course '{course_name}' not found!")
            print("💡 Please check the available courses list.")
            return
        
        # Check if already enrolled
        if course_name in self.student_courses:
            print(f"ℹ️  You are already enrolled in '{course_name}'!")
            return
        
        # Enroll in course
        self.student_courses.add(course_name)
        print(f"✅ Successfully enrolled in '{course_name}'!")
        print(f"📖 {self.course_descriptions[course_name]}")
    
    def enroll_multiple_courses(self):
        """Enroll in multiple courses at once"""
        print("\n" + "="*50)
        print("           ENROLL IN MULTIPLE COURSES")
        print("="*50)
        
        if not self.available_courses:
            print("❌ No courses available for enrollment!")
            return
        
        print("Enter course names separated by commas:")
        print("Example: Mathematics, Computer Science, Physics")
        
        courses_input = input("\nCourses: ").strip()
        
        if not courses_input:
            print("❌ No courses entered!")
            return
        
        # Process input courses
        requested_courses = {course.strip().title() for course in courses_input.split(',')}
        
        # Find valid and invalid courses
        valid_courses = requested_courses & self.available_courses
        invalid_courses = requested_courses - self.available_courses
        already_enrolled = requested_courses & self.student_courses
        new_courses = valid_courses - self.student_courses
        
        # Display results
        if invalid_courses:
            print(f"\n❌ Courses not found: {', '.join(sorted(invalid_courses))}")
        
        if already_enrolled:
            print(f"ℹ️  Already enrolled: {', '.join(sorted(already_enrolled))}")
        
        if new_courses:
            # Use set union to add multiple courses
            self.student_courses = self.student_courses.union(new_courses)
            print(f"✅ Successfully enrolled in: {', '.join(sorted(new_courses))}")
            print(f"📊 Total courses enrolled: {len(self.student_courses)}")
        else:
            print("ℹ️  No new courses were enrolled.")
    
    def remove_course(self):
        """Remove a course from enrollment"""
        print("\n" + "="*50)
        print("           REMOVE COURSE")
        print("="*50)
        
        if not self.student_courses:
            print("📭 You are not enrolled in any courses!")
            return
        
        course_name = input("Enter course name to remove: ").strip().title()
        
        # Using remove() - will raise error if course not found
        if course_name in self.student_courses:
            self.student_courses.remove(course_name)
            print(f"✅ Successfully removed '{course_name}' from your courses!")
            print(f"📊 Remaining courses: {len(self.student_courses)}")
        else:
            print(f"❌ You are not enrolled in '{course_name}'!")
            print("💡 Check your enrolled courses list.")
    
    def safe_remove_course(self):
        """Safely remove a course using discard() (no error if not found)"""
        print("\n" + "="*50)
        print("           SAFE REMOVE COURSE")
        print("="*50)
        
        if not self.student_courses:
            print("📭 You are not enrolled in any courses!")
            return
        
        course_name = input("Enter course name to remove: ").strip().title()
        
        # Using discard() - won't raise error if course not found
        if course_name in self.student_courses:
            self.student_courses.discard(course_name)
            print(f"✅ Successfully removed '{course_name}' from your courses!")
        else:
            print(f"ℹ️  You are not enrolled in '{course_name}'. No changes made.")
        
        print(f"📊 Total courses enrolled: {len(self.student_courses)}")
    
    def display_enrolled_courses(self):
        """Display all enrolled courses"""
        print("\n" + "="*50)
        print("           YOUR ENROLLED COURSES")
        print("="*50)
        
        if not self.student_courses:
            print("📭 You are not enrolled in any courses!")
            print("💡 Use the enrollment options to add courses.")
            return
        
        print(f"📚 Total courses enrolled: {len(self.student_courses)}")
        print("\nYour Courses:")
        print("-" * 40)
        
        for i, course in enumerate(sorted(self.student_courses), 1):
            print(f"{i:2d}. {course}")
            print(f"    📖 {self.course_descriptions[course]}")
        
        print("-" * 40)
        
        # Show enrollment statistics
        self._display_enrollment_stats()
    
    def _display_enrollment_stats(self):
        """Display enrollment statistics"""
        total_available = len(self.available_courses)
        enrolled_count = len(self.student_courses)
        available_to_enroll = total_available - enrolled_count
        enrollment_percentage = (enrolled_count / total_available) * 100
        
        print(f"\n📊 Enrollment Statistics:")
        print(f"   • Courses enrolled: {enrolled_count}/{total_available}")
        print(f"   • Enrollment rate: {enrollment_percentage:.1f}%")
        print(f"   • Available to enroll: {available_to_enroll} courses")
        
        if available_to_enroll > 0:
            available_courses = self.available_courses - self.student_courses
            print(f"   • Available courses: {', '.join(sorted(available_courses))}")
    
    def clear_all_courses(self):
        """Remove all enrolled courses"""
        print("\n" + "="*50)
        print("           CLEAR ALL COURSES")
        print("="*50)
        
        if not self.student_courses:
            print("📭 You are not enrolled in any courses!")
            return
        
        print(f"⚠️  You are about to remove all {len(self.student_courses)} enrolled courses!")
        print("Current courses:", ", ".join(sorted(self.student_courses)))
        
        confirm = input("\nAre you sure you want to clear all courses? (y/n): ").strip().lower()
        
        if confirm == 'y' or confirm == 'yes':
            self.student_courses.clear()
            print("✅ All courses have been removed!")
        else:
            print("ℹ️  Operation cancelled.")
    
    def find_recommended_courses(self):
        """Find courses that are popular but not yet enrolled"""
        print("\n" + "="*50)
        print("           RECOMMENDED COURSES")
        print("="*50)
        
        # Popular courses (you could make this dynamic based on actual data)
        popular_courses = {'Computer Science', 'Mathematics', 'Economics', 'Psychology'}
        
        # Find popular courses not yet enrolled
        recommended = popular_courses - self.student_courses
        
        if not recommended:
            print("🎉 You're already enrolled in all popular courses!")
            return
        
        print("💡 Based on popularity, we recommend:")
        for course in sorted(recommended):
            if course in self.available_courses:
                print(f"   • {course}: {self.course_descriptions[course]}")
    
    def set_operations_demo(self):
        """Demonstrate various set operations"""
        print("\n" + "="*50)
        print("           SET OPERATIONS DEMONSTRATION")
        print("="*50)
        
        print("🧮 Set Operations in Action:")
        print("-" * 40)
        
        # Union - All courses either available or enrolled
        all_related_courses = self.available_courses | self.student_courses
        print(f"1. Union (All related courses): {len(all_related_courses)} courses")
        
        # Intersection - Courses both available and enrolled
        enrolled_available = self.available_courses & self.student_courses
        print(f"2. Intersection (Enrolled & Available): {len(enrolled_available)} courses")
        
        # Difference - Available but not enrolled
        available_not_enrolled = self.available_courses - self.student_courses
        print(f"3. Difference (Available - Enrolled): {len(available_not_enrolled)} courses")
        
        # Symmetric Difference - Courses in one set but not both
        exclusive_courses = self.available_courses ^ self.student_courses
        print(f"4. Symmetric Difference (Exclusive to one set): {len(exclusive_courses)} courses")
        
        # Subset check
        is_subset = self.student_courses.issubset(self.available_courses)
        print(f"5. All enrolled courses are available: {is_subset}")
        
        # Superset check
        is_superset = self.available_courses.issuperset(self.student_courses)
        print(f"6. Available courses include all enrolled: {is_superset}")
        
        print("-" * 40)
    
    def course_suggestions(self):
        """Suggest courses based on current enrollment"""
        print("\n" + "="*50)
        print("           COURSE SUGGESTIONS")
        print("="*50)
        
        if not self.student_courses:
            print("💡 Since you're not enrolled in any courses, we recommend starting with:")
            starter_courses = ['Mathematics', 'Computer Science', 'English Literature']
            for course in starter_courses:
                if course in self.available_courses:
                    print(f"   • {course}")
            return
        
        # Group courses by category
        science_courses = {'Mathematics', 'Physics', 'Chemistry', 'Biology', 'Computer Science'}
        humanities_courses = {'English Literature', 'History', 'Art and Design', 'Psychology'}
        social_science_courses = {'Economics', 'Psychology'}
        
        # Find what categories student is enrolled in
        enrolled_science = self.student_courses & science_courses
        enrolled_humanities = self.student_courses & humanities_courses
        enrolled_social = self.student_courses & social_science_courses
        
        print("Based on your current enrollment, consider these courses:")
        
        if enrolled_science and not enrolled_humanities:
            suggestions = humanities_courses - self.student_courses
            print("   🎨 Humanities:", ", ".join(sorted(suggestions)))
        
        if enrolled_humanities and not enrolled_science:
            suggestions = science_courses - self.student_courses
            print("   🔬 Science:", ", ".join(sorted(suggestions)))
        
        if not enrolled_social:
            suggestions = social_science_courses - self.student_courses
            print("   📈 Social Science:", ", ".join(sorted(suggestions)))
    
    def run(self):
        """Main program loop"""
        print("="*60)
        print("        STUDENT COURSE ENROLLMENT SYSTEM")
        print("="*60)
        print("🎓 Using Python Sets for Efficient Course Management!")
        
        while True:
            print("\n📋 ENROLLMENT MENU:")
            print("1. 📚 View Available Courses")
            print("2. ✅ Enroll in Single Course")
            print("3. 📝 Enroll in Multiple Courses")
            print("4. 🗑️  Remove Course (Strict)")
            print("5. 🔄 Remove Course (Safe)")
            print("6. 📋 View Enrolled Courses")
            print("7. 🧹 Clear All Courses")
            print("8. 💡 Get Recommended Courses")
            print("9. 🧮 Set Operations Demo")
            print("10. 🎯 Course Suggestions")
            print("11. 🚪 Exit")
            
            choice = input("\nEnter your choice (1-11): ").strip()
            
            if choice == '1':
                self.display_available_courses()
            elif choice == '2':
                self.enroll_in_course()
            elif choice == '3':
                self.enroll_multiple_courses()
            elif choice == '4':
                self.remove_course()
            elif choice == '5':
                self.safe_remove_course()
            elif choice == '6':
                self.display_enrolled_courses()
            elif choice == '7':
                self.clear_all_courses()
            elif choice == '8':
                self.find_recommended_courses()
            elif choice == '9':
                self.set_operations_demo()
            elif choice == '10':
                self.course_suggestions()
            elif choice == '11':
                # Final enrollment summary
                if self.student_courses:
                    print(f"\n🎓 Final Enrollment Summary:")
                    print(f"   Courses enrolled: {len(self.student_courses)}")
                    print(f"   Your courses: {', '.join(sorted(self.student_courses))}")
                else:
                    print("\n📭 You didn't enroll in any courses.")
                
                print("\n" + "="*50)
                print("   Thank you for using Course Enrollment System!")
                print("="*50)
                break
            else:
                print("❌ Invalid choice! Please enter a number between 1-11.")

# Create and run the enrollment system
if __name__ == "__main__":
    enrollment_system = CourseEnrollmentSystem()
    enrollment_system.run()