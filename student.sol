
// pragma solidity ^0.8.0;

// contract StudentData {
//     // Structure
//     struct Student {
//         uint256 id;
//         string name;
//         uint8 age;
//         string course;
//     }

//     // Array of structures
//     Student[] public students;

//     event StudentAdded(uint256 id, string name);
//     event FallbackCalled(address sender, uint256 value, bytes data);

//     function addStudent(
//         uint256 id,
//         string memory name,
//         uint8 age,
//         string memory course
//     ) public {
//         students.push(Student(id, name, age, course));
//         emit StudentAdded(id, name);
//     }

//     function getStudent(uint256 index)
//         public
//         view
//         returns (uint256, string memory, uint8, string memory)
//     {
//         require(index < students.length, "Invalid index");
//         Student memory s = students[index];
//         return (s.id, s.name, s.age, s.course);
//     }

//     function getStudentCount() public view returns (uint256) {
//         return students.length;
//     }

//     // Fallback: runs when a function that does not exist is called
//     fallback() external payable {
//         emit FallbackCalled(msg.sender, msg.value, msg.data);
//     }

//     // Runs when plain Ether is sent with no data
//     receive() external payable {}
// }


// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract StudentData {

    // Structure
    struct Student {
        uint rollNo;
        string name;
        uint marks;
    }

    // Array
    Student[] public students;

    uint public fallbackCount;

    // Add student
    function addStudent(
        uint rollNo,
        string memory name,
        uint marks
    ) public {
        students.push(Student(rollNo, name, marks));
    }

    // Get total students
    function getCount() public view returns (uint) {
        return students.length;
    }

    // Fallback function
    fallback() external {
        fallbackCount++;
    }
}