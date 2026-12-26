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
# package org.allbinary.graphics.j2me.workarea.properties

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
# from javax.swing.JPanel import JPanel


@java_inherited_overloads
class PropertiesJPanel(JPanel):
    def _java_defaults(self):
        vars(self).setdefault("rotateJButton", None)
        vars(self).setdefault("copyVerticalJButton", None)
        vars(self).setdefault("leftJButton", None)
        vars(self).setdefault("rotateJPanel", None)
        vars(self).setdefault("angleJTextField", None)
        vars(self).setdefault("workAreaPropertiesJPanel", None)
        vars(self).setdefault("modifierJPanel", None)
        vars(self).setdefault("upJButton", None)
        vars(self).setdefault("jPanel8", None)
        vars(self).setdefault("downJButton", None)
        vars(self).setdefault("jPanel7", None)
        vars(self).setdefault("rightJButton", None)
        vars(self).setdefault("copyHorizontalJButton", None)

    def _init_fields(self):
        if "rotateJButton" not in vars(self): self.rotateJButton = None
        if "copyVerticalJButton" not in vars(self): self.copyVerticalJButton = None
        if "leftJButton" not in vars(self): self.leftJButton = None
        if "rotateJPanel" not in vars(self): self.rotateJPanel = None
        if "angleJTextField" not in vars(self): self.angleJTextField = None
        if "workAreaPropertiesJPanel" not in vars(self): self.workAreaPropertiesJPanel = None
        if "modifierJPanel" not in vars(self): self.modifierJPanel = None
        if "upJButton" not in vars(self): self.upJButton = None
        if "jPanel8" not in vars(self): self.jPanel8 = None
        if "downJButton" not in vars(self): self.downJButton = None
        if "jPanel7" not in vars(self): self.jPanel7 = None
        if "rightJButton" not in vars(self): self.rightJButton = None
        if "copyHorizontalJButton" not in vars(self): self.copyHorizontalJButton = None
    

    def __init__(self):
        PropertiesJPanel._java_defaults(self)
        super(PropertiesJPanel, self).__init__()
        PropertiesJPanel._init_fields(self)
        self.initComponents()
    

    @java_hints(panel="JPanel")
    def set(self, panel):
        self.workAreaPropertiesJPanel.add(panel)
        self.repaint()
    

    def initComponents(self):
        self.workAreaPropertiesJPanel = JPanel()
        self.modifierJPanel = JPanel()
        self.copyVerticalJButton = JButton()
        self.copyHorizontalJButton = JButton()
        self.rotateJPanel = JPanel()
        self.rotateJButton = JButton()
        self.angleJTextField = JTextField()
        self.jPanel7 = JPanel()
        self.upJButton = JButton()
        self.downJButton = JButton()
        self.jPanel8 = JPanel()
        self.leftJButton = JButton()
        self.rightJButton = JButton()
        self.setLayout(GridLayout(2, 1))
        self.workAreaPropertiesJPanel.setLayout(GridLayout())
        self.add(self.workAreaPropertiesJPanel)
        self.modifierJPanel.setLayout(GridLayout(6, 0))
        self.copyVerticalJButton.setFont(Font("Dialog", 0, 10))
        self.copyVerticalJButton.setText("Copy Vertical")
        self.modifierJPanel.add(self.copyVerticalJButton)
        self.copyHorizontalJButton.setFont(Font("Dialog", 0, 10))
        self.copyHorizontalJButton.setText("Copy Horizontal")
        self.modifierJPanel.add(self.copyHorizontalJButton)
        self.rotateJPanel.setLayout(GridLayout(1, 2))
        self.rotateJButton.setFont(Font("Dialog", 0, 10))
        self.rotateJButton.setText("Rotate")
        self.rotateJPanel.add(self.rotateJButton)
        self.angleJTextField.setText("Angle")
        self.rotateJPanel.add(self.angleJTextField)
        self.modifierJPanel.add(self.rotateJPanel)
        self.jPanel7.setLayout(GridLayout(1, 2))
        self.upJButton.setFont(Font("Dialog", 0, 10))
        self.upJButton.setText("Up")
        self.jPanel7.add(self.upJButton)
        self.downJButton.setFont(Font("Dialog", 0, 10))
        self.downJButton.setText("Down")
        self.jPanel7.add(self.downJButton)
        self.modifierJPanel.add(self.jPanel7)
        self.jPanel8.setLayout(GridLayout(1, 2))
        self.leftJButton.setFont(Font("Dialog", 0, 10))
        self.leftJButton.setText("Left")
        self.jPanel8.add(self.leftJButton)
        self.rightJButton.setFont(Font("Dialog", 0, 10))
        self.rightJButton.setText("Right")
        self.jPanel8.add(self.rightJButton)
        self.modifierJPanel.add(self.jPanel8)
        self.add(self.modifierJPanel)
# from javax.swing import *
# from java.awt.Font import Font
# from java.awt.GridLayout import GridLayout
# from javax.swing.JButton import JButton
# from javax.swing.JTextField import JTextField


