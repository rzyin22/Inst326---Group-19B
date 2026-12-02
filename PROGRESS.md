<!-----



Conversion time: 1.643 seconds.


Using this Markdown file:

1. Paste this output into your source file.
2. See the notes and action items below regarding this conversion run.
3. Check the rendered output (headings, lists, code blocks, tables) for proper
   formatting and use a linkchecker before you publish this page.

Conversion notes:

* Docs™ to Markdown version 2.0β2
* Tue Dec 01 2026 20:43:06 GMT-0800 (Pacific Standard Time)
* Source doc: INST326 | Final Project Progress Update
* Tables are currently converted to HTML tables.
----->


Progress Update:

Although the game isn't playable yet, its structure is starting to form. There is an abstract Move class that Rock, Paper, and Scissors will all extend. It has working initialisation, plus methods for retrieving points and for adding and removing power-ups. The Player class also has methods for handling money. The code for battling, shopping, and creating enemies hasn't been written yet, and neither has the game loop. The existing code includes a method in Move.py for upgrading a move. It raises the move's level by 1 and adds 5 to its base points. If the move is already at level 3, it raises an error. So each time you call the method, the level and base points should go up, and on the third call you should get an error. Next, we need to finish player.py, including the luck and power-up methods, write the code that decides the winner of a match, and write our test methods. Our main issue right now is getting our files to import from one another so the classes can use each other's code, so any advice on this would be great. We're also still deciding how to use randomness for enemy moves and luck. One of our members’ laptop got water damaged, so our work on adventure.py is on hold until Wednesday, which we will then continue on the game loop.


<table>
  <tr>
   <td><strong>Teammate</strong>
   </td>
   <td><strong>Contribution so far and current status</strong>
   </td>
   <td><strong>File/function and relevant commit link(s), if available</strong>
   </td>
   <td><strong>Next implementation task</strong>
   </td>
  </tr>
  <tr>
   <td>Kamran Irannejad
   </td>
   <td>I added functions to the player class and added money functions to calculate how much money the player uses
   </td>
   <td><a href="https://github.com/rzyin22/Inst326---Group-19B/commit/a3e886775f5f858301d5005f89d95e57c8ce9895">commit</a>
   </td>
   <td>Adding the luck modifier and powerup functions in the player class
   </td>
  </tr>
  <tr>
   <td>Rosie
   </td>
   <td>Created abstract method for move(), implemented initialization and get_points, add_PU, and remove_PU functions
<p>
</td> Began work on adventure.py, started adding helper functions
   </td>
   <td><a href="https://github.com/rzyin22/Inst326---Group-19B/commit/fd62dffff623426ed9e0db054c783c5189dafb98">commit</a>
   </td>
   <td>Finish instructions and in adventure.py, work on shop.pyand opponent generation 
   </td>
  </tr>
  <tr>
   <td>Kidus Girma
   </td>
   <td>N/A (Water damage to laptop so progress halted until this Wednesday)
   </td>
   <td>N/A ( Water damage to laptop so progress halted until this Wednesday)
   </td>
   <td>N/A (Water damage to laptop so progress halted until this Wednesday)
   </td>
  </tr>
  <tr>
   <td>Efieson Estifanos
   </td>
   <td>I added the upgrade function to the Move class. It moves a move (Rock, Paper or Scissors) up one stage and adds 5 to its base score. If the move is already at stage 3, it gives an error. This function is done and working.
   </td>
   <td>Move.py
   </td>
   <td>Write the function to calculate points and make additions to the move class
   </td>
  </tr>
</table>


Next Priorities



1. Complete player.py
2. Work on the match result algorithm 
3. Work on testing functions

Current blockers:



* Ensuring that the multiple files can access the classes through import statements
* Implementing random generation of opponent stats with the random library 