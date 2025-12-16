<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Room with Drawer & Hammer</title>
  <style>
    * { margin:0; padding:0; box-sizing:border-box; }
    body { font-family: Arial, sans-serif; }

    .room {
      display: grid;
      grid-template-columns: 1fr 300px; /* wall + bigger sidebar */
      height: 100vh;
    }

    /* Wall area */
    .wall {
      background: #ddd url('assets/wall.png') center/cover no-repeat;
      position: relative;
      display: flex;
      justify-content: center;
      align-items: flex-end;
      padding-bottom: 60px;
    }

    .drawer {
      position: relative;
      width: 450px;
      height: 300px;
      cursor: pointer;
    }

    .drawer img {
      position: absolute;
      width: 100%;
      height: 100%;
      object-fit: contain;
      display: none;
    }

    .drawer img.active {
      display: block;
    }

    /* Hammer inside drawer */
    .hammerInside {
      position: absolute;
      width: 120px;
      bottom: 40px;   /* adjust to look inside drawer */
      left: 50%;
      transform: translateX(-50%);
      display: none;
      cursor: pointer;
    }
    .hammerInside.active {
      display: block;
    }

    /* Sidebar */
    .sidebar {
      background: #1a1a1a;
      display: flex;
      flex-direction: column;
      align-items: center;
      padding-top: 20px;
    }

    .hammerSidebar {
      width: 150px;
      display: none;
    }

    .hammerSidebar.active {
      display: block;
    }
  </style>
</head>
<body>
  <div class="room">
    <!-- Wall with drawer -->
    <div class="wall">
      <div class="drawer" id="drawer">
        <!-- Closed drawer -->
        <img src="assets/drawer_closed.png" id="drawerClosed" class="active" alt="Closed Drawer">
        <!-- Open drawer (same used for empty also) -->
        <img src="assets/drawer_open.png" id="drawerOpen" alt="Open Drawer">

        <!-- Hammer placed inside drawer -->
        <img src="assets/hammer.png" id="hammerInside" class="hammerInside" alt="Hammer Inside Drawer">
      </div>
    </div>

    <!-- Sidebar (only hammer image at top) -->
    <aside class="sidebar">
      <img src="assets/hammer.png" id="hammerSidebar" class="hammerSidebar" alt="Hammer in Sidebar">
    </aside>
  </div>

  <script>
    const drawerClosed = document.getElementById('drawerClosed');
    const drawerOpen = document.getElementById('drawerOpen');
    const hammerInside = document.getElementById('hammerInside');
    const hammerSidebar = document.getElementById('hammerSidebar');

    // Step 1: click closed drawer → show open drawer + hammer inside
    drawerClosed.addEventListener('click', () => {
      drawerClosed.classList.remove('active');
      drawerOpen.classList.add('active');
      hammerInside.classList.add('active');
    });

    // Step 2: click hammer inside drawer → hammer goes to sidebar, drawer stays open (empty)
    hammerInside.addEventListener('click', () => {
      hammerInside.classList.remove('active');
      hammerSidebar.classList.add('active'); // hammer appears in sidebar
      // drawerOpen remains active → same image used for empty drawer
    });
  </script>
</body>
</html>
