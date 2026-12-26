# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.graphics.j2me

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
import sys
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.gui.dialog.FileJDialogListenerInterface import FileJDialogListenerInterface
from ab.org.allbinary.gui.dialog.HashMapJDialogListenerInterface import HashMapJDialogListenerInterface
# from java.awt.event.KeyListener import KeyListener
# from javax.swing.JFrame import JFrame


@java_inherited_overloads
class MyFrame(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(JFrame, FileJDialogListenerInterface, HashMapJDialogListenerInterface, KeyListener))
    MAXWORKAREAS = 10
    numberOfWorkAreas = 0
    PATH = "G:/mnt/bc/mydev/work/graphics/AllBinaryGraphicsJavaApplication"
    SAVE_PATH = None
    TEMPLATE_EXPORT_PATH = None
    statusJLabel = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("guiLog", None)
        vars(self).setdefault("xslHelper", None)
        vars(self).setdefault("JAVA_TEMPLATE", None)
        vars(self).setdefault("SAVEEXTENSION", None)
        vars(self).setdefault("JAVAEXTENSION", None)
        vars(self).setdefault("fileJDialog", None)
        vars(self).setdefault("rotateJDialog", None)
        vars(self).setdefault("animateJButton", None)
        vars(self).setdefault("autoDamageJMenuItem", None)
        vars(self).setdefault("autoExplodeJMenuItem", None)
        vars(self).setdefault("autoGrowJMenuItem", None)
        vars(self).setdefault("autoRotateGenerationJMenuItem", None)
        vars(self).setdefault("autoSheildMenuItem", None)
        vars(self).setdefault("autoShrinkJMenuItem", None)
        vars(self).setdefault("centerJMenuItem", None)
        vars(self).setdefault("copyJMenuItem1", None)
        vars(self).setdefault("exitJMenuItem", None)
        vars(self).setdefault("explodeAllJMenuItem", None)
        vars(self).setdefault("exportJMenuItem1", None)
        vars(self).setdefault("fileJMenu", None)
        vars(self).setdefault("frameJMenu", None)
        vars(self).setdefault("generateJMenu", None)
        vars(self).setdefault("insertAfterJMenuItem", None)
        vars(self).setdefault("insertBeforeJMenuItem", None)
        vars(self).setdefault("jButton1", None)
        vars(self).setdefault("jButton2", None)
        vars(self).setdefault("jButton3", None)
        vars(self).setdefault("jButton4", None)
        vars(self).setdefault("jButton41", None)
        vars(self).setdefault("jButton5", None)
        vars(self).setdefault("jMenu1", None)
        vars(self).setdefault("jMenuItem1", None)
        vars(self).setdefault("jPanel1", None)
        vars(self).setdefault("jTabbedPane", None)
        vars(self).setdefault("jToolBar1", None)
        vars(self).setdefault("mainJPanel", None)
        vars(self).setdefault("menuJMenuBar", None)
        vars(self).setdefault("newJMenuItem", None)
        vars(self).setdefault("nextFrameJMenuItem", None)
        vars(self).setdefault("objectJMenu", None)
        vars(self).setdefault("openJButton", None)
        vars(self).setdefault("openJMenuItem", None)
        vars(self).setdefault("playJButton", None)
        vars(self).setdefault("previousFrameJMenuItem", None)
        vars(self).setdefault("removeJMenuItem", None)
        vars(self).setdefault("saveAsJMenuItem", None)
        vars(self).setdefault("saveJButton", None)
        vars(self).setdefault("saveJMenuItem", None)
        vars(self).setdefault("statusJPanel", None)
        vars(self).setdefault("stopJjButton", None)
        vars(self).setdefault("viewJMenu", None)
        vars(self).setdefault("zoomInJMenuItem", None)
        vars(self).setdefault("zoomOutJMenuItem", None)

    def _init_fields(self):
        from ab.org.allbinary.data.tree.dom.XslHelper import XslHelper
        from ab.org.allbinary.logic.communication.log.GuiLog import GuiLog
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.guiLog = GuiLog.getInstance()
        self.xslHelper = XslHelper.getInstance()
        self.JAVA_TEMPLATE = "svgExport.xsl"
        self.SAVEEXTENSION = ".gxml"
        self.JAVAEXTENSION = ".javax"
        if "fileJDialog" not in vars(self): self.fileJDialog = None
        if "rotateJDialog" not in vars(self): self.rotateJDialog = None
        if "animateJButton" not in vars(self): self.animateJButton = None
        if "autoDamageJMenuItem" not in vars(self): self.autoDamageJMenuItem = None
        if "autoExplodeJMenuItem" not in vars(self): self.autoExplodeJMenuItem = None
        if "autoGrowJMenuItem" not in vars(self): self.autoGrowJMenuItem = None
        if "autoRotateGenerationJMenuItem" not in vars(self): self.autoRotateGenerationJMenuItem = None
        if "autoSheildMenuItem" not in vars(self): self.autoSheildMenuItem = None
        if "autoShrinkJMenuItem" not in vars(self): self.autoShrinkJMenuItem = None
        if "centerJMenuItem" not in vars(self): self.centerJMenuItem = None
        if "copyJMenuItem1" not in vars(self): self.copyJMenuItem1 = None
        if "exitJMenuItem" not in vars(self): self.exitJMenuItem = None
        if "explodeAllJMenuItem" not in vars(self): self.explodeAllJMenuItem = None
        if "exportJMenuItem1" not in vars(self): self.exportJMenuItem1 = None
        if "fileJMenu" not in vars(self): self.fileJMenu = None
        if "frameJMenu" not in vars(self): self.frameJMenu = None
        if "generateJMenu" not in vars(self): self.generateJMenu = None
        if "insertAfterJMenuItem" not in vars(self): self.insertAfterJMenuItem = None
        if "insertBeforeJMenuItem" not in vars(self): self.insertBeforeJMenuItem = None
        if "jButton1" not in vars(self): self.jButton1 = None
        if "jButton2" not in vars(self): self.jButton2 = None
        if "jButton3" not in vars(self): self.jButton3 = None
        if "jButton4" not in vars(self): self.jButton4 = None
        if "jButton41" not in vars(self): self.jButton41 = None
        if "jButton5" not in vars(self): self.jButton5 = None
        if "jMenu1" not in vars(self): self.jMenu1 = None
        if "jMenuItem1" not in vars(self): self.jMenuItem1 = None
        if "jPanel1" not in vars(self): self.jPanel1 = None
        if "jTabbedPane" not in vars(self): self.jTabbedPane = None
        if "jToolBar1" not in vars(self): self.jToolBar1 = None
        if "mainJPanel" not in vars(self): self.mainJPanel = None
        if "menuJMenuBar" not in vars(self): self.menuJMenuBar = None
        if "newJMenuItem" not in vars(self): self.newJMenuItem = None
        if "nextFrameJMenuItem" not in vars(self): self.nextFrameJMenuItem = None
        if "objectJMenu" not in vars(self): self.objectJMenu = None
        if "openJButton" not in vars(self): self.openJButton = None
        if "openJMenuItem" not in vars(self): self.openJMenuItem = None
        if "playJButton" not in vars(self): self.playJButton = None
        if "previousFrameJMenuItem" not in vars(self): self.previousFrameJMenuItem = None
        if "removeJMenuItem" not in vars(self): self.removeJMenuItem = None
        if "saveAsJMenuItem" not in vars(self): self.saveAsJMenuItem = None
        if "saveJButton" not in vars(self): self.saveJButton = None
        if "saveJMenuItem" not in vars(self): self.saveJMenuItem = None
        if "statusJPanel" not in vars(self): self.statusJPanel = None
        if "stopJjButton" not in vars(self): self.stopJjButton = None
        if "viewJMenu" not in vars(self): self.viewJMenu = None
        if "zoomInJMenuItem" not in vars(self): self.zoomInJMenuItem = None
        if "zoomOutJMenuItem" not in vars(self): self.zoomOutJMenuItem = None
    

    def __init__(self):
        MyFrame._java_defaults(self)
        from ab.org.allbinary.graphics.j2me.dialog.RotateJDialog import RotateJDialog
        from ab.org.allbinary.gui.dialog.FileJDialog import FileJDialog
        super(MyFrame, self).__init__()
        MyFrame._init_fields(self)
        self.initComponents()
        self.setSize(Dimension(550, 400))
        self.mainJPanel.setSize(Dimension(550, 400))
        self.jTabbedPane.setSize(Dimension(550, 400))
        self.fileJDialog = FileJDialog()
        self.fileJDialog.addFinishedListener(self)
        self.rotateJDialog = RotateJDialog(self, False)
    

    def initComponents(self):
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        self.jToolBar1 = JToolBar()
        self.jButton2 = JButton()
        self.saveJButton = JButton()
        self.jButton1 = JButton()
        self.openJButton = JButton()
        self.jButton3 = JButton()
        self.jButton4 = JButton()
        self.jButton41 = JButton()
        self.jButton5 = JButton()
        self.animateJButton = JButton()
        self.playJButton = JButton()
        self.stopJjButton = JButton()
        self.jPanel1 = JPanel()
        self.mainJPanel = JPanel()
        self.jTabbedPane = JTabbedPane()
        self.statusJPanel = JPanel()
        MyFrame.statusJLabel = JLabel()
        self.menuJMenuBar = JMenuBar()
        self.fileJMenu = JMenu()
        self.newJMenuItem = JMenuItem()
        self.openJMenuItem = JMenuItem()
        self.saveJMenuItem = JMenuItem()
        self.saveAsJMenuItem = JMenuItem()
        self.exportJMenuItem1 = JMenuItem()
        self.exitJMenuItem = JMenuItem()
        self.viewJMenu = JMenu()
        self.zoomInJMenuItem = JMenuItem()
        self.zoomOutJMenuItem = JMenuItem()
        self.objectJMenu = JMenu()
        self.explodeAllJMenuItem = JMenuItem()
        self.frameJMenu = JMenu()
        self.previousFrameJMenuItem = JMenuItem()
        self.nextFrameJMenuItem = JMenuItem()
        self.removeJMenuItem = JMenuItem()
        self.copyJMenuItem1 = JMenuItem()
        self.insertAfterJMenuItem = JMenuItem()
        self.insertBeforeJMenuItem = JMenuItem()
        self.generateJMenu = JMenu()
        self.centerJMenuItem = JMenuItem()
        self.autoDamageJMenuItem = JMenuItem()
        self.autoExplodeJMenuItem = JMenuItem()
        self.autoGrowJMenuItem = JMenuItem()
        self.jMenuItem1 = JMenuItem()
        self.autoRotateGenerationJMenuItem = JMenuItem()
        self.autoSheildMenuItem = JMenuItem()
        self.autoShrinkJMenuItem = JMenuItem()
        self.jMenu1 = JMenu()
        _java_listener_owner = self
        class _JavaListenerN69289(WindowAdapter):
            
            

            @java_hints(evt="WindowEvent")
            def windowClosing(self, evt):
                (self if hasattr(self, "exitForm") else _java_listener_owner).exitForm(evt)
        self.addWindowListener(_JavaListenerN69289()
            )
        self.jButton2.setText("New")
        _java_listener_owner = self
        class _JavaListenerN69428(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "jButton2ActionPerformed") else _java_listener_owner).jButton2ActionPerformed(evt)
        self.jButton2.addActionListener(_JavaListenerN69428()
            )
        self.jToolBar1.add(self.jButton2)
        self.saveJButton.setText("Save")
        _java_listener_owner = self
        class _JavaListenerN69604(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "saveJButtonActionPerformed") else _java_listener_owner).saveJButtonActionPerformed(evt)
        self.saveJButton.addActionListener(_JavaListenerN69604()
            )
        self.jToolBar1.add(self.saveJButton)
        self.jButton1.setText("Export")
        _java_listener_owner = self
        class _JavaListenerN69780(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "jButton1ActionPerformed") else _java_listener_owner).jButton1ActionPerformed(evt)
        self.jButton1.addActionListener(_JavaListenerN69780()
            )
        self.jToolBar1.add(self.jButton1)
        self.openJButton.setText("Open")
        _java_listener_owner = self
        class _JavaListenerN69956(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "openJButtonActionPerformed") else _java_listener_owner).openJButtonActionPerformed(evt)
        self.openJButton.addActionListener(_JavaListenerN69956()
            )
        self.jToolBar1.add(self.openJButton)
        self.jButton3.setText("Copy")
        self.jToolBar1.add(self.jButton3)
        self.jButton4.setText("Insert Before")
        self.jToolBar1.add(self.jButton4)
        self.jButton41.setText("Insert After")
        self.jToolBar1.add(self.jButton41)
        self.jButton5.setText("Delete")
        self.jToolBar1.add(self.jButton5)
        self.animateJButton.setText("AnimateEdit")
        self.jToolBar1.add(self.animateJButton)
        self.playJButton.setText("Play")
        _java_listener_owner = self
        class _JavaListenerN70467(MouseAdapter):
            
            

            @java_hints(evt="MouseEvent")
            def mousePressed(self, evt):
                (self if hasattr(self, "playJButtonMousePressed") else _java_listener_owner).playJButtonMousePressed(evt)
        self.playJButton.addMouseListener(_JavaListenerN70467()
            )
        self.jToolBar1.add(self.playJButton)
        self.stopJjButton.setText("Stop")
        _java_listener_owner = self
        class _JavaListenerN70643(MouseAdapter):
            
            

            @java_hints(evt="MouseEvent")
            def mousePressed(self, evt):
                (self if hasattr(self, "stopJjButtonMousePressed") else _java_listener_owner).stopJjButtonMousePressed(evt)
        self.stopJjButton.addMouseListener(_JavaListenerN70643()
            )
        self.jToolBar1.add(self.stopJjButton)
        self.getContentPane().add(self.jToolBar1, BorderLayout.NORTH)
        self.jPanel1.setLayout(GridLayout(1, 0))
        self.mainJPanel.setLayout(GridLayout(1, 0))
        self.jTabbedPane.setMinimumSize(Dimension(550, 400))
        _java_listener_owner = self
        class _JavaListenerN70986(ChangeListener):
            
            

            @java_hints(evt="ChangeEvent")
            def stateChanged(self, evt):
                (self if hasattr(self, "jTabbedPaneStateChanged") else _java_listener_owner).jTabbedPaneStateChanged(evt)
        self.jTabbedPane.addChangeListener(_JavaListenerN70986()
            )
        self.mainJPanel.add(self.jTabbedPane)
        self.jPanel1.add(self.mainJPanel)
        self.getContentPane().add(self.jPanel1, BorderLayout.CENTER)
        self.statusJPanel.setLayout(GridLayout(1, 0))
        MyFrame.statusJLabel.setText("Status Bar")
        self.statusJPanel.add(MyFrame.statusJLabel)
        self.getContentPane().add(self.statusJPanel, BorderLayout.SOUTH)
        self.fileJMenu.setText("File")
        _java_listener_owner = self
        class _JavaListenerN71425(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "fileJMenuActionPerformed") else _java_listener_owner).fileJMenuActionPerformed(evt)
        self.fileJMenu.addActionListener(_JavaListenerN71425()
            )
        self.newJMenuItem.setText("New")
        _java_listener_owner = self
        class _JavaListenerN71564(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "newJMenuItemActionPerformed") else _java_listener_owner).newJMenuItemActionPerformed(evt)
        self.newJMenuItem.addActionListener(_JavaListenerN71564()
            )
        self.fileJMenu.add(self.newJMenuItem)
        self.openJMenuItem.setText("Open")
        _java_listener_owner = self
        class _JavaListenerN71740(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "openJMenuItemActionPerformed") else _java_listener_owner).openJMenuItemActionPerformed(evt)
        self.openJMenuItem.addActionListener(_JavaListenerN71740()
            )
        self.fileJMenu.add(self.openJMenuItem)
        self.saveJMenuItem.setText("Save")
        _java_listener_owner = self
        class _JavaListenerN71916(MouseAdapter):
            
            

            @java_hints(evt="MouseEvent")
            def mousePressed(self, evt):
                (self if hasattr(self, "saveJMenuItemMousePressed") else _java_listener_owner).saveJMenuItemMousePressed(evt)
        self.saveJMenuItem.addMouseListener(_JavaListenerN71916()
            )
        self.fileJMenu.add(self.saveJMenuItem)
        self.saveAsJMenuItem.setText("SaveAs")
        self.fileJMenu.add(self.saveAsJMenuItem)
        self.exportJMenuItem1.setText("Export")
        _java_listener_owner = self
        class _JavaListenerN72159(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "exportJMenuItem1ActionPerformed") else _java_listener_owner).exportJMenuItem1ActionPerformed(evt)
        self.exportJMenuItem1.addActionListener(_JavaListenerN72159()
            )
        self.fileJMenu.add(self.exportJMenuItem1)
        self.exitJMenuItem.setText("Exit")
        _java_listener_owner = self
        class _JavaListenerN72335(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "exitJMenuItemActionPerformed") else _java_listener_owner).exitJMenuItemActionPerformed(evt)
        self.exitJMenuItem.addActionListener(_JavaListenerN72335()
            )
        self.fileJMenu.add(self.exitJMenuItem)
        self.menuJMenuBar.add(self.fileJMenu)
        self.viewJMenu.setText("View")
        self.zoomInJMenuItem.setText("Zoom In")
        _java_listener_owner = self
        class _JavaListenerN72578(MouseAdapter):
            
            

            @java_hints(evt="MouseEvent")
            def mousePressed(self, evt):
                (self if hasattr(self, "zoomInJMenuItemMousePressed") else _java_listener_owner).zoomInJMenuItemMousePressed(evt)
        self.zoomInJMenuItem.addMouseListener(_JavaListenerN72578()
            )
        self.viewJMenu.add(self.zoomInJMenuItem)
        self.zoomOutJMenuItem.setText("Zoom Out")
        _java_listener_owner = self
        class _JavaListenerN72754(MouseAdapter):
            
            

            @java_hints(evt="MouseEvent")
            def mousePressed(self, evt):
                (self if hasattr(self, "zoomOutJMenuItemMousePressed") else _java_listener_owner).zoomOutJMenuItemMousePressed(evt)
        self.zoomOutJMenuItem.addMouseListener(_JavaListenerN72754()
            )
        self.viewJMenu.add(self.zoomOutJMenuItem)
        self.menuJMenuBar.add(self.viewJMenu)
        self.objectJMenu.setText("Objects")
        self.explodeAllJMenuItem.setText("Explode All")
        _java_listener_owner = self
        class _JavaListenerN72997(MouseAdapter):
            
            

            @java_hints(evt="MouseEvent")
            def mousePressed(self, evt):
                (self if hasattr(self, "explodeAllJMenuItemMousePressed") else _java_listener_owner).explodeAllJMenuItemMousePressed(evt)
        self.explodeAllJMenuItem.addMouseListener(_JavaListenerN72997()
            )
        self.objectJMenu.add(self.explodeAllJMenuItem)
        self.menuJMenuBar.add(self.objectJMenu)
        self.frameJMenu.setText("Frame")
        _java_listener_owner = self
        class _JavaListenerN73210(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "frameJMenuActionPerformed") else _java_listener_owner).frameJMenuActionPerformed(evt)
        self.frameJMenu.addActionListener(_JavaListenerN73210()
            )
        self.previousFrameJMenuItem.setText("Previous")
        self.frameJMenu.add(self.previousFrameJMenuItem)
        self.nextFrameJMenuItem.setText(CommonLabels.getInstance().NEXT)
        self.frameJMenu.add(self.nextFrameJMenuItem)
        self.removeJMenuItem.setText("Remove")
        self.frameJMenu.add(self.removeJMenuItem)
        self.copyJMenuItem1.setText("Copy")
        self.frameJMenu.add(self.copyJMenuItem1)
        self.insertAfterJMenuItem.setText("Ins After")
        self.frameJMenu.add(self.insertAfterJMenuItem)
        self.insertBeforeJMenuItem.setText("Ins Before")
        self.frameJMenu.add(self.insertBeforeJMenuItem)
        self.menuJMenuBar.add(self.frameJMenu)
        self.generateJMenu.setText("Generate")
        self.centerJMenuItem.setText("Center")
        _java_listener_owner = self
        class _JavaListenerN73838(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "centerJMenuItemActionPerformed") else _java_listener_owner).centerJMenuItemActionPerformed(evt)
        self.centerJMenuItem.addActionListener(_JavaListenerN73838()
            )
        self.generateJMenu.add(self.centerJMenuItem)
        self.autoDamageJMenuItem.setText("Damage")
        self.generateJMenu.add(self.autoDamageJMenuItem)
        self.autoExplodeJMenuItem.setText("Explode")
        _java_listener_owner = self
        class _JavaListenerN74081(MouseAdapter):
            
            

            @java_hints(evt="MouseEvent")
            def mousePressed(self, evt):
                (self if hasattr(self, "autoExplodeJMenuItemMousePressed") else _java_listener_owner).autoExplodeJMenuItemMousePressed(evt)
        self.autoExplodeJMenuItem.addMouseListener(_JavaListenerN74081()
            )
        self.generateJMenu.add(self.autoExplodeJMenuItem)
        self.autoGrowJMenuItem.setText("Grow")
        self.generateJMenu.add(self.autoGrowJMenuItem)
        self.jMenuItem1.setText("Mirror")
        _java_listener_owner = self
        class _JavaListenerN74324(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "jMenuItem1ActionPerformed") else _java_listener_owner).jMenuItem1ActionPerformed(evt)
        self.jMenuItem1.addActionListener(_JavaListenerN74324()
            )
        self.generateJMenu.add(self.jMenuItem1)
        self.autoRotateGenerationJMenuItem.setText("Rotate")
        _java_listener_owner = self
        class _JavaListenerN74500(MouseAdapter):
            
            

            @java_hints(evt="MouseEvent")
            def mousePressed(self, evt):
                (self if hasattr(self, "autoRotateGenerationJMenuItemMousePressed") else _java_listener_owner).autoRotateGenerationJMenuItemMousePressed(evt)
        self.autoRotateGenerationJMenuItem.addMouseListener(_JavaListenerN74500()
            )
        self.generateJMenu.add(self.autoRotateGenerationJMenuItem)
        self.autoSheildMenuItem.setText("Shield")
        self.generateJMenu.add(self.autoSheildMenuItem)
        self.autoShrinkJMenuItem.setText("Shrink")
        self.generateJMenu.add(self.autoShrinkJMenuItem)
        self.menuJMenuBar.add(self.generateJMenu)
        self.jMenu1.setText("Help")
        self.menuJMenuBar.add(self.jMenu1)
        self.setJMenuBar(self.menuJMenuBar)
        self.pack()
    

    @java_hints(evt="MouseEvent")
    def explodeAllJMenuItemMousePressed(self, evt):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEvent import MyCanvasEvent
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventService import MyCanvasEventService
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventSource import MyCanvasEventSource
        try:
            MyCanvasEventService.fire(MyCanvasEvent(MyCanvasEventSource(MyCanvasEventService.EXPLODE, None)))
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "explodeAllJMenuItemMousePressed", e)
    

    @java_hints(evt="MouseEvent")
    def autoExplodeJMenuItemMousePressed(self, evt):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEvent import MyCanvasEvent
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventService import MyCanvasEventService
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventSource import MyCanvasEventSource
        try:
            MyCanvasEventService.fire(MyCanvasEvent(MyCanvasEventSource(MyCanvasEventService.AUTOEXPLODE, None)))
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "autoExplodeJMenuItemMousePressed", e)
    

    @java_hints(evt="MouseEvent")
    def stopJjButtonMousePressed(self, evt):
        self.getSelectedWorkArea().stop()
    

    @java_hints(evt="MouseEvent")
    def playJButtonMousePressed(self, evt):
        self.getSelectedWorkArea().play()
    

    @java_hints(evt="MouseEvent")
    def autoRotateGenerationJMenuItemMousePressed(self, evt):
        self.rotateJDialog.setVisible(True)
    

    @java_hints(evt="MouseEvent")
    def zoomOutJMenuItemMousePressed(self, evt):
        self.getSelectedWorkArea().changeZoom(-1)
    

    @java_hints(evt="MouseEvent")
    def zoomInJMenuItemMousePressed(self, evt):
        self.getSelectedWorkArea().changeZoom(1)
    

    @java_hints(evt="ActionEvent")
    def openJMenuItemActionPerformed(self, evt):
        self.openGraphics()
    

    @java_hints(evt="ActionEvent")
    def exportJMenuItem1ActionPerformed(self, evt):
        self.export()
    

    @java_hints(evt="MouseEvent")
    def saveJMenuItemMousePressed(self, evt):
        self.save()
    

    @java_hints(evt="ChangeEvent")
    def jTabbedPaneStateChanged(self, evt):
        self.updateSelectedWorkArea()
    

    @java_hints(evt="ActionEvent")
    def frameJMenuActionPerformed(self, evt):
        pass
    

    @java_hints(evt="ActionEvent")
    def exitJMenuItemActionPerformed(self, evt):
        __import__("ab.java.lang.System", fromlist=["System"]).System.exit(0)
    

    @java_hints(evt="ActionEvent")
    def newJMenuItemActionPerformed(self, evt):
        self.newGraphics()
    

    @java_hints(evt="ActionEvent")
    def fileJMenuActionPerformed(self, evt):
        pass
    

    @java_hints(evt="WindowEvent")
    def exitForm(self, evt):
        __import__("ab.java.lang.System", fromlist=["System"]).System.exit(0)
    

    @java_hints(evt="ActionEvent")
    def openJButtonActionPerformed(self, evt):
        self.openGraphics()
    

    @java_hints(evt="ActionEvent")
    def jButton2ActionPerformed(self, evt):
        self.newGraphics()
    

    @java_hints(evt="ActionEvent")
    def centerJMenuItemActionPerformed(self, evt):
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEvent import MyCanvasEvent
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventService import MyCanvasEventService
        from ab.org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventSource import MyCanvasEventSource
        try:
            MyCanvasEventService.fire(MyCanvasEvent(MyCanvasEventSource(MyCanvasEventService.CENTER, None)))
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "centerJMenuItemActionPerformed", e)
    

    @java_hints(evt="ActionEvent")
    def saveJButtonActionPerformed(self, evt):
        self.save()
    

    @java_hints(evt="ActionEvent")
    def jButton1ActionPerformed(self, evt):
        self.export()
    

    @java_hints(evt="ActionEvent")
    def jMenuItem1ActionPerformed(self, evt):
        try:
            self.getSelectedWorkArea().autoMirror()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "centerJMenuItemActionPerformed", e)
    

    @java_hints(files="list[File]")
    def onFiles(self, files):
        from ab.java.io.File import File
        from ab.org.allbinary.dom.DomHelper import DomHelper
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaDom import WorkAreaDom
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaJPanel import WorkAreaJPanel
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaJPanelInterface import WorkAreaJPanelInterface
        from ab.org.w3c.dom.Document import Document
        try:
            self.logUtil.putF("Reading: " + java_str(files), self, "onFiles")
            for index in range(0, len(files)):
                document = DomHelper.getInstance().createDocument(files[index])
                workAreaJPanel = WorkAreaJPanel(WorkAreaDom(document), self.getSize())
                workAreaJPanel.setLayout(GridLayout(1, 1))
                self.add(workAreaJPanel)
            self.fileJDialog.setVisible(False)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "onFiles", e)
    

    def newGraphics(self):
        from ab.org.allbinary.graphics.j2me.dialog.NewWorkAreaJDialog import NewWorkAreaJDialog
        from ab.org.allbinary.log.LOGGING import LOGGING
        try:
            newName = "graphic" + unicode(MyFrame.numberOfWorkAreas)
            dim = self.getSize()
            newDialog = NewWorkAreaJDialog(self, False, dim, newName)
        except Exception as e:
            if LOGGING.contains(LOGGING.MENUEVENT):
                (getattr(self.guiLog, "put_j4_1", self.guiLog.put) if type(self.guiLog).__name__ == "GuiLog" else self.guiLog.put)(self.commonStrings.EXCEPTION, self, "newJMenuItemActionPerformed", e)
    

    def openGraphics(self):
        from ab.org.allbinary.log.LOGGING import LOGGING
        try:
            self.logUtil.putF("Starting", self, "openImageJMenuItemActionPerformed")
            self.fileJDialog.setVisible(True)
        except Exception as e:
            if LOGGING.contains(LOGGING.MENUEVENT):
                (getattr(self.guiLog, "put_j4_1", self.guiLog.put) if type(self.guiLog).__name__ == "GuiLog" else self.guiLog.put)(self.commonStrings.EXCEPTION, self, "open", e)
    

    def export(self):
        from ab.java.io.File import File
        from ab.org.allbinary.dom.DomHelper import DomHelper
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaJPanelInterface import WorkAreaJPanelInterface
        from ab.org.allbinary.log.LOGGING import LOGGING
        from ab.org.w3c.dom.Document import Document
        try:
            workAreaJPanel = self.jTabbedPane.getSelectedComponent()
            file = File((MyFrame.SAVE_PATH if MyFrame.SAVE_PATH is not None else "null") + "/" + (_js if [_js for _js in (workAreaJPanel.getName(),)][0] is not None else "null") + (self.JAVAEXTENSION if self.JAVAEXTENSION is not None else "null"))
            document = workAreaJPanel.toDocument()
            self.logUtil.putF("Export: " + (_js if [_js for _js in (DomHelper.getInstance().toString(document),)][0] is not None else "null"), self, "exportJMenuItem1ActionPerformed")
            self.xslHelper.export(file, (MyFrame.TEMPLATE_EXPORT_PATH if MyFrame.TEMPLATE_EXPORT_PATH is not None else "null") + "/" + (self.JAVA_TEMPLATE if self.JAVA_TEMPLATE is not None else "null"), document)
        except Exception as e:
            if LOGGING.contains(LOGGING.MENUEVENT):
                (getattr(self.guiLog, "put_j4_1", self.guiLog.put) if type(self.guiLog).__name__ == "GuiLog" else self.guiLog.put)(self.commonStrings.EXCEPTION, self, "export", e)
    

    def save(self):
        from ab.java.io.File import File
        from ab.org.allbinary.dom.DomHelper import DomHelper
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaJPanelInterface import WorkAreaJPanelInterface
        from ab.org.allbinary.log.LOGGING import LOGGING
        try:
            workAreaJPanel = self.jTabbedPane.getSelectedComponent()
            DomHelper.getInstance().save(File((MyFrame.SAVE_PATH if MyFrame.SAVE_PATH is not None else "null") + "/" + (_js if [_js for _js in (workAreaJPanel.getName(),)][0] is not None else "null") + (self.SAVEEXTENSION if self.SAVEEXTENSION is not None else "null")), workAreaJPanel.toDocument())
        except Exception as e:
            if LOGGING.contains(LOGGING.MENUEVENT):
                (getattr(self.guiLog, "put_j4_1", self.guiLog.put) if type(self.guiLog).__name__ == "GuiLog" else self.guiLog.put)(self.commonStrings.EXCEPTION, self, self.commonStrings.SAVE, e)
    

    # throws Exception
    @java_hints(hashMap="HashMap")
    def onHashMap(self, hashMap):
        from ab.java.util.HashMap import HashMap
        angleIncrementInteger = hashMap.get((0))
        totalRotationInteger = hashMap.get((1))
        self.getSelectedWorkArea().autoRotate(int(angleIncrementInteger), int(totalRotationInteger))
    

    def getSelectedWorkArea(self):
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaJPanelInterface import WorkAreaJPanelInterface
        return self.jTabbedPane.getSelectedComponent()
    

    def updateSelectedWorkArea(self):
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaJPanelInterface import WorkAreaJPanelInterface
        numberOfTabs = self.jTabbedPane.getTabCount()
        for index in range(0, numberOfTabs):
            workAreaJPanel = self.jTabbedPane.getComponentAt(index)
            workAreaJPanel.deselect()
        workAreaJPanel = self.jTabbedPane.getSelectedComponent()
        if workAreaJPanel is not None:
            workAreaJPanel.select()
    

    # throws Exception
    @java_hints(newCanvasInterface="WorkAreaJPanelInterface")
    def add(self, newCanvasInterface):
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaJPanelInterface import WorkAreaJPanelInterface
        from ab.org.allbinary.log.LOGGING import LOGGING
        try:
            MyFrame.numberOfWorkAreas = MyFrame.numberOfWorkAreas + 1 if MyFrame.numberOfWorkAreas != 2147483647 else -2147483648
            if MyFrame.numberOfWorkAreas == MyFrame.MAXWORKAREAS:
                raise Exception()
            self.jTabbedPane.addTab(newCanvasInterface.getName(), newCanvasInterface)
            self.jTabbedPane.setSelectedComponent(newCanvasInterface)
            animationThread = JavaThread(target=newCanvasInterface.run)
            animationThread.start()
            self.updateSelectedWorkArea()
        except Exception as e:
            if LOGGING.contains(LOGGING.GRAPHICSCREATION):
                (getattr(self.guiLog, "put_j4_1", self.guiLog.put) if type(self.guiLog).__name__ == "GuiLog" else self.guiLog.put)(self.commonStrings.EXCEPTION, self, "addNewCanvas", e)
    

    @java_hints(keyEvent="KeyEvent")
    def keyPressed(self, keyEvent):
        self.getSelectedWorkArea().keyPressed(keyEvent)
    

    @java_hints(keyEvent="KeyEvent")
    def keyReleased(self, keyEvent):
        pass
    

    @java_hints(keyEvent="KeyEvent")
    def keyTyped(self, keyEvent):
        pass
    

    @staticmethod
    @java_hints(args="list[str]")
    def main(args):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            AngleFactory.getInstance()
            SmallIntegerSingletonFactory.getInstance().init()
            MyFrame().show()
        except Exception as e:
            logUtil = LogUtil.getInstance()
            logUtil.put(CommonStrings.getInstance().EXCEPTION, None, "main", e)
# from java.awt import *
# from java.io.File import File
# from java.util.HashMap import HashMap
# from javax.swing import *
# from org.allbinary.data.tree.dom.XslHelper import XslHelper
# from org.allbinary.dom.DomHelper import DomHelper
# from org.allbinary.graphics.j2me.dialog.NewWorkAreaJDialog import NewWorkAreaJDialog
# from org.allbinary.graphics.j2me.dialog.RotateJDialog import RotateJDialog
# from org.allbinary.graphics.j2me.workarea.WorkAreaDom import WorkAreaDom
# from org.allbinary.graphics.j2me.workarea.WorkAreaJPanel import WorkAreaJPanel
# from org.allbinary.graphics.j2me.workarea.WorkAreaJPanelInterface import WorkAreaJPanelInterface
# from org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEvent import MyCanvasEvent
# from org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventService import MyCanvasEventService
# from org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventSource import MyCanvasEventSource
# from org.allbinary.gui.dialog.FileJDialog import FileJDialog
# from org.allbinary.log.LOGGING import LOGGING
# from org.allbinary.logic.communication.log.GuiLog import GuiLog
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from java.awt.BorderLayout import BorderLayout
# from java.awt.Dimension import Dimension
# from java.awt.GridLayout import GridLayout
# from java.awt.event.ActionEvent import ActionEvent
# from java.awt.event.ActionListener import ActionListener
# from java.awt.event.KeyEvent import KeyEvent
# from java.awt.event.MouseAdapter import MouseAdapter
# from java.awt.event.MouseEvent import MouseEvent
# from java.awt.event.WindowAdapter import WindowAdapter
# from java.awt.event.WindowEvent import WindowEvent
# from javax.swing.JButton import JButton
# from javax.swing.JLabel import JLabel
# from javax.swing.JMenu import JMenu
# from javax.swing.JMenuBar import JMenuBar
# from javax.swing.JMenuItem import JMenuItem
# from javax.swing.JPanel import JPanel
# from javax.swing.JTabbedPane import JTabbedPane
# from javax.swing.JToolBar import JToolBar
# from javax.swing.event.ChangeEvent import ChangeEvent
# from javax.swing.event.ChangeListener import ChangeListener


def _MyFrame_SAVE_PATH():
    return (MyFrame.PATH if MyFrame.PATH is not None else "null") + "/save"

lazy_static(MyFrame, "SAVE_PATH", _MyFrame_SAVE_PATH)

def _MyFrame_TEMPLATE_EXPORT_PATH():
    return (MyFrame.PATH if MyFrame.PATH is not None else "null") + "/templates/export"

lazy_static(MyFrame, "TEMPLATE_EXPORT_PATH", _MyFrame_TEMPLATE_EXPORT_PATH)

