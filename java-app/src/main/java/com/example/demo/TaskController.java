package com.example.demo;

import org.springframework.web.bind.annotation.*;
import java.util.*;

@RestController
@RequestMapping("/api")
public class TaskController {

    private List<String> tasks = new ArrayList<>();

    @GetMapping("/hello")
    public String hello() {
        return "Welcome to Java Application Version 1.1";
    }

    @PostMapping("/tasks")
    public String addTask(@RequestBody Map<String, String> data) {
        tasks.add(data.get("name"));
        return "Task added successfully";
    }

    @GetMapping("/tasks")
    public List<String> getTasks() {
        return tasks;
    }
}
