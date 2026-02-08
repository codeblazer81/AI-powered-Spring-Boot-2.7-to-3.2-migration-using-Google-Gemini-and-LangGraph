"""
Script to create a dummy Spring Boot 2.7 application for testing the migration agent.
This creates a deliberately broken application that will fail when migrating to Spring Boot 3.
"""
import os


def create_dummy_app(base_path: str = "sample_app"):
    """
    Creates a dummy Spring Boot 2.7 application with common migration issues.
    
    Args:
        base_path: Base directory to create the app in
    """
    print("🏗️  Creating dummy Spring Boot 2.7 application...")
    
    # Ensure base path exists
    if not os.path.exists(base_path):
        os.makedirs(base_path)
    
    # Create Maven directory structure
    src_main_java = os.path.join(base_path, "src", "main", "java", "com", "example")
    os.makedirs(src_main_java, exist_ok=True)
    
    src_test_java = os.path.join(base_path, "src", "test", "java", "com", "example")
    os.makedirs(src_test_java, exist_ok=True)
    
    src_main_resources = os.path.join(base_path, "src", "main", "resources")
    os.makedirs(src_main_resources, exist_ok=True)
    
    # Create pom.xml with Spring Boot 2.7.5
    pom_content = """<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0" 
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 
         https://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>2.7.5</version>
        <relativePath/>
    </parent>
    
    <groupId>com.example</groupId>
    <artifactId>spring-boot-migration-test</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>spring-boot-migration-test</name>
    <description>Test project for Spring Boot migration</description>
    
    <properties>
        <java.version>11</java.version>
        <maven.compiler.source>11</maven.compiler.source>
        <maven.compiler.target>11</maven.compiler.target>
    </properties>
    
    <dependencies>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-web</artifactId>
        </dependency>
        
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-data-jpa</artifactId>
        </dependency>
        
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-validation</artifactId>
        </dependency>
        
        <dependency>
            <groupId>com.h2database</groupId>
            <artifactId>h2</artifactId>
            <scope>runtime</scope>
        </dependency>
        
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-test</artifactId>
            <scope>test</scope>
        </dependency>
    </dependencies>
    
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
        </plugins>
    </build>
</project>"""
    
    with open(os.path.join(base_path, "pom.xml"), "w") as f:
        f.write(pom_content)
    
    # Create main application class
    main_app_content = """package com.example;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class DemoApplication {

    public static void main(String[] args) {
        SpringApplication.run(DemoApplication.class, args);
    }

}"""
    
    with open(os.path.join(src_main_java, "DemoApplication.java"), "w") as f:
        f.write(main_app_content)
    
    # Create controller with javax imports (will break in Spring Boot 3)
    controller_content = """package com.example;

import javax.persistence.Entity;
import javax.persistence.Id;
import javax.servlet.http.HttpServletRequest;
import javax.validation.Valid;
import javax.validation.constraints.NotBlank;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class DemoController {
    
    @GetMapping("/hello")
    public String hello(HttpServletRequest request) {
        return "Hello from Spring Boot 2.7! User IP: " + request.getRemoteAddr();
    }
    
    @PostMapping("/users")
    public String createUser(@Valid @RequestBody UserRequest userRequest) {
        return "User created: " + userRequest.getName();
    }
    
    public static class UserRequest {
        @NotBlank
        private String name;
        
        public String getName() { return name; }
        public void setName(String name) { this.name = name; }
    }
}

@Entity
class User {
    @Id 
    private Long id;
    
    private String name;
    private String email;
    
    // Default constructor
    public User() {}
    
    // Getters and setters
    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }
    
    public String getName() { return name; }
    public void setName(String name) { this.name = name; }
    
    public String getEmail() { return email; }
    public void setEmail(String email) { this.email = email; }
}"""
    
    with open(os.path.join(src_main_java, "DemoController.java"), "w") as f:
        f.write(controller_content)
    
    # Create a service class with more javax imports
    service_content = """package com.example;

import javax.persistence.EntityManager;
import javax.persistence.PersistenceContext;
import javax.validation.constraints.NotNull;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.util.List;

@Service
@Transactional
public class UserService {
    
    @PersistenceContext
    private EntityManager entityManager;
    
    public List<User> findAllUsers() {
        return entityManager.createQuery("SELECT u FROM User u", User.class).getResultList();
    }
    
    public User saveUser(@NotNull User user) {
        if (user.getId() == null) {
            entityManager.persist(user);
        } else {
            user = entityManager.merge(user);
        }
        return user;
    }
    
    public User findById(Long id) {
        return entityManager.find(User.class, id);
    }
}"""
    
    with open(os.path.join(src_main_java, "UserService.java"), "w") as f:
        f.write(service_content)
    
    # Create application.properties
    app_properties_content = """# H2 Database configuration
spring.datasource.url=jdbc:h2:mem:testdb
spring.datasource.driverClassName=org.h2.Driver
spring.datasource.username=sa
spring.datasource.password=password

# JPA configuration
spring.jpa.database-platform=org.hibernate.dialect.H2Dialect
spring.jpa.hibernate.ddl-auto=create-drop
spring.jpa.show-sql=true

# H2 Console (for testing)
spring.h2.console.enabled=true
"""
    
    with open(os.path.join(src_main_resources, "application.properties"), "w") as f:
        f.write(app_properties_content)
    
    # Create a simple test class
    test_content = """package com.example;

import org.junit.jupiter.api.Test;
import org.springframework.boot.test.context.SpringBootTest;

@SpringBootTest
class DemoApplicationTests {

    @Test
    void contextLoads() {
        // This test will help verify that the application context loads correctly
    }

}"""
    
    with open(os.path.join(src_test_java, "DemoApplicationTests.java"), "w") as f:
        f.write(test_content)
    
    print(f"✅ Dummy Spring Boot 2.7 application created in: {base_path}")
    print("📋 Created files:")
    print("   - pom.xml (Spring Boot 2.7.5, Java 11)")
    print("   - DemoApplication.java (Main application)")
    print("   - DemoController.java (REST controller with javax imports)")
    print("   - UserService.java (Service with javax.persistence)")
    print("   - application.properties (H2 database config)")
    print("   - DemoApplicationTests.java (Basic test)")
    print("\n⚠️  This application uses javax.* imports that will break in Spring Boot 3")
    print("🎯 Perfect for testing the migration agent!")


if __name__ == "__main__":
    create_dummy_app()