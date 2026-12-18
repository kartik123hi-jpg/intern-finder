window.MATH_M1 = [
  {
    domain: "Algebra", diff: 1, type: "mc",
    stem: `<p>4<i>x</i> &minus; 9 = 23</p><p>What value of <i>x</i> is the solution to the given equation?</p>`,
    choices: [`3.5`, `8`, `14`, `32`],
    answer: 1,
    why: `Adding 9 to both sides gives 4<i>x</i> = 32, so <i>x</i> = 8.`
  },
  {
    domain: "PSDA", diff: 1, type: "mc",
    stem: `<p>A cyclist rides at a constant speed of 18 kilometers per hour. At this speed, how many meters does the cyclist travel in 1 minute? (1 kilometer = 1,000 meters)</p>`,
    choices: [`0.3`, `30`, `300`, `1,080`],
    answer: 2,
    why: `18 kilometers per hour is 18,000 meters per 60 minutes, and 18,000 &divide; 60 = 300 meters per minute.`
  },
  {
    domain: "Advanced Math", diff: 1, type: "mc",
    stem: `<p>The function <i>f</i> is defined by <i>f</i>(<i>x</i>) = <i>x</i><sup>2</sup> &minus; 3<i>x</i> + 5. What is the value of <i>f</i>(&minus;2)?</p>`,
    choices: [`&minus;5`, `3`, `7`, `15`],
    answer: 3,
    why: `<i>f</i>(&minus;2) = (&minus;2)<sup>2</sup> &minus; 3(&minus;2) + 5 = 4 + 6 + 5 = 15.`
  },
  {
    domain: "Geometry & Trig", diff: 1, type: "spr",
    stem: `<svg width="320" height="200" viewBox="0 0 320 200" xmlns="http://www.w3.org/2000/svg"><line x1="20" y1="60" x2="290" y2="60" stroke="black" stroke-width="1.5"/><line x1="20" y1="145" x2="290" y2="145" stroke="black" stroke-width="1.5"/><line x1="214.5" y1="22.3" x2="111" y2="181.6" stroke="black" stroke-width="1.5"/><text x="297" y="65" font-size="14" font-family="serif" font-style="italic" fill="black">&#8467;</text><text x="297" y="150" font-size="14" font-family="serif" font-style="italic" fill="black">m</text><text x="210" y="53" font-size="14" font-family="serif" fill="black">57&#176;</text><text x="146" y="175" font-size="14" font-family="serif" fill="black"><tspan font-style="italic">x</tspan>&#176;</text></svg><p>In the figure, line <i>&#8467;</i> is parallel to line <i>m</i>. What is the value of <i>x</i>?</p>`,
    answer: ["123"],
    why: `The angle at line <i>m</i> that corresponds to the 57&deg; angle also measures 57&deg;, and the angle marked <i>x</i>&deg; forms a straight line with it, so <i>x</i> = 180 &minus; 57 = 123.`
  },
  {
    domain: "Algebra", diff: 1, type: "mc",
    stem: `<p>A plumber charges a fixed fee for each job plus an hourly rate. The equation <i>C</i> = 65<i>h</i> + 90 gives the total charge <i>C</i>, in dollars, for a job that takes <i>h</i> hours. What is the best interpretation of 90 in this context?</p>`,
    choices: [
      `The fixed fee, in dollars, that the plumber charges for each job`,
      `The amount, in dollars, that the plumber charges for each hour of work`,
      `The total charge, in dollars, for a job that takes 1 hour`,
      `The number of hours that a job takes`
    ],
    answer: 0,
    why: `When <i>h</i> = 0 the charge is <i>C</i> = 90, so 90 is the amount charged no matter how many hours the job takes, which is the fixed fee.`
  },
  {
    domain: "Advanced Math", diff: 1, type: "mc",
    stem: `<p>Which expression is equivalent to (3<i>x</i><sup>2</sup> + 5<i>x</i> &minus; 2) &minus; (<i>x</i><sup>2</sup> &minus; 4<i>x</i> + 6)?</p>`,
    choices: [
      `2<i>x</i><sup>2</sup> + <i>x</i> + 4`,
      `2<i>x</i><sup>2</sup> + <i>x</i> &minus; 8`,
      `2<i>x</i><sup>2</sup> + 9<i>x</i> + 4`,
      `2<i>x</i><sup>2</sup> + 9<i>x</i> &minus; 8`
    ],
    answer: 3,
    why: `Subtracting like terms gives (3 &minus; 1)<i>x</i><sup>2</sup> + (5 + 4)<i>x</i> + (&minus;2 &minus; 6) = 2<i>x</i><sup>2</sup> + 9<i>x</i> &minus; 8.`
  },
  {
    domain: "PSDA", diff: 1, type: "mc",
    stem: `<table><tr><th>Day</th><th>Number of customers</th></tr><tr><td>Monday</td><td>84</td></tr><tr><td>Tuesday</td><td>96</td></tr><tr><td>Wednesday</td><td>75</td></tr><tr><td>Thursday</td><td>102</td></tr><tr><td>Friday</td><td>93</td></tr></table><p>The table shows the number of customers a bakery served on each of 5 days. What is the median number of customers served per day for these 5 days?</p>`,
    choices: [`75`, `90`, `93`, `102`],
    answer: 2,
    why: `In order from least to greatest the values are 75, 84, 93, 96, 102, so the middle value is 93.`
  },
  {
    domain: "Algebra", diff: 2, type: "spr",
    stem: `<p>5<i>x</i> + 2<i>y</i> = 7<br>3<i>x</i> &minus; 2<i>y</i> = 5</p><p>The solution to the given system of equations is (<i>x</i>, <i>y</i>). What is the value of <i>x</i>?</p>`,
    answer: ["3/2", "1.5"],
    why: `Adding the two equations eliminates <i>y</i> and gives 8<i>x</i> = 12, so <i>x</i> = 12/8 = 3/2.`
  },
  {
    domain: "Advanced Math", diff: 2, type: "mc",
    stem: `<p>Which expression is equivalent to <span class="frac"><span><i>x</i><sup>2</sup> &minus; 9</span><span><i>x</i><sup>2</sup> + <i>x</i> &minus; 6</span></span>, where <i>x</i> &gt; 2?</p>`,
    choices: [
      `<span class="frac"><span><i>x</i> &minus; 3</span><span><i>x</i> + 2</span></span>`,
      `<span class="frac"><span><i>x</i> &minus; 3</span><span><i>x</i> &minus; 2</span></span>`,
      `<span class="frac"><span><i>x</i> + 3</span><span><i>x</i> &minus; 2</span></span>`,
      `<span class="frac"><span>&minus;9</span><span><i>x</i> &minus; 6</span></span>`
    ],
    answer: 1,
    why: `The numerator factors as (<i>x</i> &minus; 3)(<i>x</i> + 3) and the denominator as (<i>x</i> + 3)(<i>x</i> &minus; 2), so canceling the common factor <i>x</i> + 3 leaves (<i>x</i> &minus; 3)/(<i>x</i> &minus; 2).`
  },
  {
    domain: "Geometry & Trig", diff: 2, type: "mc",
    stem: `<svg width="320" height="210" viewBox="0 0 320 210" xmlns="http://www.w3.org/2000/svg"><polygon points="50,180 290,180 50,110" fill="none" stroke="black" stroke-width="1.5"/><polyline points="50,168 62,168 62,180" fill="none" stroke="black" stroke-width="1.5"/><text x="36" y="196" font-size="14" font-family="serif" fill="black">C</text><text x="294" y="196" font-size="14" font-family="serif" fill="black">A</text><text x="44" y="102" font-size="14" font-family="serif" fill="black">B</text><text x="176" y="133" font-size="14" font-family="serif" fill="black" text-anchor="middle">25</text><text x="40" y="150" font-size="14" font-family="serif" fill="black" text-anchor="end">7</text></svg><p>In right triangle <i>ABC</i> shown, angle <i>C</i> is a right angle, <i>AB</i> = 25, and <i>BC</i> = 7. What is the value of cos <i>A</i>?</p>`,
    choices: [
      `<span class="frac"><span>7</span><span>25</span></span>`,
      `<span class="frac"><span>7</span><span>24</span></span>`,
      `<span class="frac"><span>24</span><span>25</span></span>`,
      `<span class="frac"><span>24</span><span>7</span></span>`
    ],
    answer: 2,
    why: `By the Pythagorean theorem <i>AC</i> = &radic;<span class="rad">25<sup>2</sup> &minus; 7<sup>2</sup></span> = &radic;<span class="rad">576</span> = 24, so cos <i>A</i> = <i>AC</i>/<i>AB</i> = 24/25.`
  },
  {
    domain: "PSDA", diff: 2, type: "spr",
    stem: `<table><tr><th></th><th>Pizza</th><th>Salad</th><th>Sandwich</th><th>Total</th></tr><tr><th>Grade 10</th><td>42</td><td>27</td><td>31</td><td>100</td></tr><tr><th>Grade 11</th><td>38</td><td>18</td><td>44</td><td>100</td></tr><tr><th>Total</th><td>80</td><td>45</td><td>75</td><td>200</td></tr></table><p>The table summarizes the results of a survey in which 200 students each chose their preferred lunch option. If one of the students who chose salad is selected at random, what is the probability that the student is in grade 11?</p>`,
    answer: ["2/5", ".4", "0.4", "18/45"],
    why: `45 students chose salad and 18 of them are in grade 11, so the probability is 18/45 = 2/5.`
  },
  {
    domain: "Algebra", diff: 2, type: "mc",
    stem: `<p>In the <i>xy</i>-plane, line <i>k</i> passes through the points (&minus;2, 7) and (4, &minus;5). Which equation defines line <i>k</i>?</p>`,
    choices: [
      `<i>y</i> = &minus;2<i>x</i> + 3`,
      `<i>y</i> = &minus;2<i>x</i> + 11`,
      `<i>y</i> = &minus;<span class="frac"><span>1</span><span>2</span></span><i>x</i> + 6`,
      `<i>y</i> = 2<i>x</i> + 11`
    ],
    answer: 0,
    why: `The slope is (&minus;5 &minus; 7)/(4 &minus; (&minus;2)) = &minus;12/6 = &minus;2, and substituting (&minus;2, 7) into <i>y</i> = &minus;2<i>x</i> + <i>b</i> gives 7 = 4 + <i>b</i>, so <i>b</i> = 3.`
  },
  {
    domain: "Advanced Math", diff: 2, type: "mc",
    stem: `<p>The function <i>V</i> is defined by <i>V</i>(<i>t</i>) = 1,200(0.85)<sup><i>t</i></sup>, where <i>V</i>(<i>t</i>) is the estimated value, in dollars, of a laptop <i>t</i> years after it was purchased. Which of the following is the best interpretation of 0.85 in this context?</p>`,
    choices: [
      `Each year, the estimated value of the laptop decreases by $0.85.`,
      `Each year, the estimated value of the laptop decreases by 85%.`,
      `Each year, the estimated value of the laptop decreases by $180.`,
      `Each year, the estimated value of the laptop decreases by 15%.`
    ],
    answer: 3,
    why: `Multiplying by 0.85 each year keeps 85% of the previous value, so the value decreases by 100% &minus; 85% = 15% each year.`
  },
  {
    domain: "Geometry & Trig", diff: 2, type: "mc",
    stem: `<p>A circle has center <i>O</i> and a radius of 9. Points <i>A</i> and <i>B</i> lie on the circle, and the measure of angle <i>AOB</i> is 80&deg;. What is the length of minor arc <i>AB</i>?</p>`,
    choices: [`2&pi;`, `4&pi;`, `8&pi;`, `18&pi;`],
    answer: 1,
    why: `The arc is 80/360 = 2/9 of the circumference 2&pi;(9) = 18&pi;, so its length is (2/9)(18&pi;) = 4&pi;.`
  },
  {
    domain: "Algebra", diff: 2, type: "spr",
    stem: `<p><span class="frac"><span>3</span><span>4</span></span><i>x</i> &minus; <span class="frac"><span>1</span><span>2</span></span><i>y</i> = 5</p><p>Based on the given equation, what is the value of 3<i>x</i> &minus; 2<i>y</i>?</p>`,
    answer: ["20"],
    why: `Multiplying both sides of the equation by 4 gives 3<i>x</i> &minus; 2<i>y</i> = 20.`
  },
  {
    domain: "Advanced Math", diff: 3, type: "mc",
    stem: `<p>&radic;<span class="rad">2<i>x</i> + 7</span> = <i>x</i> + 2</p><p>What are all values of <i>x</i> that satisfy the given equation?</p>`,
    choices: [
      `1 only`,
      `&minus;3 only`,
      `&minus;3 and 1`,
      `There are no values of <i>x</i> that satisfy the equation.`
    ],
    answer: 0,
    why: `Squaring gives 2<i>x</i> + 7 = <i>x</i><sup>2</sup> + 4<i>x</i> + 4, so (<i>x</i> + 3)(<i>x</i> &minus; 1) = 0, but <i>x</i> = &minus;3 makes the right side &minus;1, which cannot equal a square root, so only <i>x</i> = 1 works.`
  },
  {
    domain: "PSDA", diff: 3, type: "mc",
    stem: `<p>The price of a bicycle was increased by <i>p</i>%. Later, the increased price was decreased by <i>p</i>%. The final price was 91% of the original price. What is the value of <i>p</i>?</p>`,
    choices: [`3`, `4.5`, `9`, `30`],
    answer: 3,
    why: `The final price is (1 + <i>p</i>/100)(1 &minus; <i>p</i>/100) = 1 &minus; (<i>p</i>/100)<sup>2</sup> times the original, so (<i>p</i>/100)<sup>2</sup> = 0.09, <i>p</i>/100 = 0.3, and <i>p</i> = 30.`
  },
  {
    domain: "Algebra", diff: 3, type: "spr",
    stem: `<p><span class="frac"><span>1</span><span>2</span></span><i>x</i> &minus; <span class="frac"><span>3</span><span>4</span></span><i>y</i> = 5<br><i>ax</i> &minus; 6<i>y</i> = 11</p><p>In the given system of equations, <i>a</i> is a constant. If the system has no solution, what is the value of <i>a</i>?</p>`,
    answer: ["4"],
    why: `Multiplying the first equation by 8 gives 4<i>x</i> &minus; 6<i>y</i> = 40, so the lines are parallel and distinct (no solution) exactly when <i>a</i> = 4, since 11 &ne; 40.`
  },
  {
    domain: "Geometry & Trig", diff: 3, type: "mc",
    stem: `<svg width="320" height="225" viewBox="0 0 320 225" xmlns="http://www.w3.org/2000/svg"><polygon points="160,20 40,200 290,200" fill="none" stroke="black" stroke-width="1.5"/><line x1="88" y1="128" x2="238" y2="128" stroke="black" stroke-width="1.5"/><text x="160" y="15" font-size="14" font-family="serif" fill="black" text-anchor="middle">A</text><text x="28" y="214" font-size="14" font-family="serif" fill="black">B</text><text x="294" y="214" font-size="14" font-family="serif" fill="black">C</text><text x="80" y="132" font-size="14" font-family="serif" fill="black" text-anchor="end">D</text><text x="245" y="132" font-size="14" font-family="serif" fill="black">E</text><text x="118" y="72" font-size="14" font-family="serif" fill="black" text-anchor="end">6</text><text x="56" y="168" font-size="14" font-family="serif" fill="black" text-anchor="end">4</text></svg><p>In the figure, segment <i>DE</i> is parallel to segment <i>BC</i>, <i>AD</i> = 6, and <i>DB</i> = 4. The area of triangle <i>ADE</i> is 36 square units. What is the area, in square units, of quadrilateral <i>DBCE</i>?</p>`,
    choices: [`16`, `24`, `64`, `100`],
    answer: 2,
    why: `Triangle <i>ADE</i> is similar to triangle <i>ABC</i> with scale factor <i>AD</i>/<i>AB</i> = 6/10 = 3/5, so their areas are in the ratio 9 : 25, the area of triangle <i>ABC</i> is 36(25/9) = 100, and the area of <i>DBCE</i> is 100 &minus; 36 = 64.`
  },
  {
    domain: "Advanced Math", diff: 3, type: "mc",
    stem: `<p>In the <i>xy</i>-plane, the graph of <i>y</i> = <i>x</i><sup>2</sup> &minus; 4<i>x</i> + 10 and the graph of <i>y</i> = 2<i>x</i> + <i>k</i>, where <i>k</i> is a constant, intersect at exactly one point. What is the value of <i>k</i>?</p>`,
    choices: [`1`, `6`, `7`, `10`],
    answer: 0,
    why: `Setting <i>x</i><sup>2</sup> &minus; 4<i>x</i> + 10 = 2<i>x</i> + <i>k</i> gives <i>x</i><sup>2</sup> &minus; 6<i>x</i> + (10 &minus; <i>k</i>) = 0, which has exactly one solution when its discriminant 36 &minus; 4(10 &minus; <i>k</i>) equals 0, so <i>k</i> = 1.`
  },
  {
    domain: "Advanced Math", diff: 3, type: "spr",
    stem: `<p>The function <i>f</i> is defined by <i>f</i>(<i>x</i>) = <i>ax</i><sup>2</sup> + <i>bx</i> + <i>c</i>, where <i>a</i>, <i>b</i>, and <i>c</i> are constants. The graph of <i>y</i> = <i>f</i>(<i>x</i>) in the <i>xy</i>-plane has <i>x</i>-intercepts at (&minus;1, 0) and (7, 0), and the minimum value of <i>f</i>(<i>x</i>) is &minus;32. What is the value of <i>a</i> + <i>b</i> + <i>c</i>?</p>`,
    answer: ["-24"],
    why: `Write <i>f</i>(<i>x</i>) = <i>a</i>(<i>x</i> + 1)(<i>x</i> &minus; 7); the minimum occurs at <i>x</i> = 3, where <i>f</i>(3) = &minus;16<i>a</i> = &minus;32 gives <i>a</i> = 2, and <i>a</i> + <i>b</i> + <i>c</i> = <i>f</i>(1) = 2(2)(&minus;6) = &minus;24.`
  },
  {
    domain: "Algebra", diff: 3, type: "mc",
    stem: `<p>A school club is selling T-shirts for $15 each and hats for $8 each. The club can sell at most 60 items in total, and it must earn at least $660 from these sales. What is the minimum number of T-shirts the club must sell to meet both of these conditions?</p>`,
    choices: [`25`, `26`, `34`, `44`],
    answer: 1,
    why: `With <i>t</i> T-shirts the most hats the club can sell is 60 &minus; <i>t</i>, so it needs 15<i>t</i> + 8(60 &minus; <i>t</i>) &ge; 660, which gives 7<i>t</i> &ge; 180, or <i>t</i> &ge; 25.7, so the minimum is 26.`
  }
];
