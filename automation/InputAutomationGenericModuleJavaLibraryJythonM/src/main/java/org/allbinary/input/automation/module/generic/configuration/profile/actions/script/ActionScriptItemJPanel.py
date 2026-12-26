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
# package org.allbinary.input.automation.module.generic.configuration.profile.actions.script

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
# from javax.swing.JPanel import JPanel


@java_inherited_overloads
class ActionScriptItemJPanel(JPanel):
    def _java_defaults(self):
        vars(self).setdefault("childActionScriptConditionJPanel", None)
        vars(self).setdefault("newActionScriptConditionJPanel", None)
        vars(self).setdefault("newActionScriptInputJPanel", None)
        vars(self).setdefault("removeJPanel", None)
        vars(self).setdefault("scriptItemJPanel", None)

    def _init_fields(self):
        if "childActionScriptConditionJPanel" not in vars(self): self.childActionScriptConditionJPanel = None
        if "newActionScriptConditionJPanel" not in vars(self): self.newActionScriptConditionJPanel = None
        if "newActionScriptInputJPanel" not in vars(self): self.newActionScriptInputJPanel = None
        if "removeJPanel" not in vars(self): self.removeJPanel = None
        if "scriptItemJPanel" not in vars(self): self.scriptItemJPanel = None
    

    def __init__(self):
        ActionScriptItemJPanel._java_defaults(self)
        super(ActionScriptItemJPanel, self).__init__()
        ActionScriptItemJPanel._init_fields(self)
        self.initComponents()
    

    def getNewActionScriptInputJPanel(self):
        return self.newActionScriptInputJPanel
    

    @java_hints(newActionScriptInputJPanel="JPanel")
    def setNewActionScriptInputJPanel(self, newActionScriptInputJPanel):
        self.newActionScriptInputJPanel = newActionScriptInputJPanel
    

    def getRemoveJPanel(self):
        return self.removeJPanel
    

    @java_hints(removeJPanel="JPanel")
    def setRemoveJPanel(self, removeJPanel):
        self.removeJPanel = removeJPanel
    

    def getScriptItemJPanel(self):
        return self.scriptItemJPanel
    

    @java_hints(scriptItemJPanel="JPanel")
    def setScriptItemJPanel(self, scriptItemJPanel):
        self.scriptItemJPanel = scriptItemJPanel
    

    def getNewActionScriptConditionJPanel(self):
        return self.newActionScriptConditionJPanel
    

    @java_hints(newActionScriptConditionJPanel="JPanel")
    def setNewActionScriptConditionJPanel(self, newActionScriptConditionJPanel):
        self.newActionScriptConditionJPanel = newActionScriptConditionJPanel
    

    def getChildActionScriptConditionJPanel(self):
        return self.childActionScriptConditionJPanel
    

    @java_hints(childActionScriptConditionJPanel="JPanel")
    def setChildActionScriptConditionJPanel(self, childActionScriptConditionJPanel):
        self.childActionScriptConditionJPanel = childActionScriptConditionJPanel
    

    def initComponents(self):
        self.newActionScriptInputJPanel = JPanel()
        self.childActionScriptConditionJPanel = JPanel()
        self.newActionScriptConditionJPanel = JPanel()
        self.scriptItemJPanel = JPanel()
        self.removeJPanel = JPanel()
        self.newActionScriptInputJPanel.setLayout(GridLayout(1, 0))
        childActionScriptConditionJPanelLayout = GroupLayout(self.childActionScriptConditionJPanel)
        self.childActionScriptConditionJPanel.setLayout(childActionScriptConditionJPanelLayout)
        childActionScriptConditionJPanelLayout.setHorizontalGroup(childActionScriptConditionJPanelLayout.createParallelGroup(GroupLayout.Alignment.LEADING).addGap(0, 229, 32767))
        childActionScriptConditionJPanelLayout.setVerticalGroup(childActionScriptConditionJPanelLayout.createParallelGroup(GroupLayout.Alignment.LEADING).addGap(0, 8, 32767))
        self.newActionScriptConditionJPanel.setLayout(GridLayout(1, 0))
        self.scriptItemJPanel.setLayout(GridLayout(1, 1))
        self.removeJPanel.setLayout(GridLayout(1, 1))
        self.removeJPanel.setMinimumSize(Dimension(30, 20))
        layout = GroupLayout(self)
        self.setLayout(layout)
        layout.setHorizontalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createSequentialGroup().addComponent(self.scriptItemJPanel, GroupLayout.PREFERRED_SIZE, 167, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.removeJPanel, GroupLayout.DEFAULT_SIZE, 56, 32767)).addComponent(self.newActionScriptInputJPanel, GroupLayout.DEFAULT_SIZE, 229, 32767).addComponent(self.newActionScriptConditionJPanel, GroupLayout.DEFAULT_SIZE, 229, 32767).addComponent(self.childActionScriptConditionJPanel, GroupLayout.DEFAULT_SIZE, GroupLayout.DEFAULT_SIZE, 32767))
        layout.setVerticalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createSequentialGroup().addGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addComponent(self.scriptItemJPanel, GroupLayout.DEFAULT_SIZE, 31, 32767).addComponent(self.removeJPanel, GroupLayout.Alignment.TRAILING, GroupLayout.DEFAULT_SIZE, 31, 32767)).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.childActionScriptConditionJPanel, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.newActionScriptConditionJPanel, GroupLayout.PREFERRED_SIZE, 28, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.newActionScriptInputJPanel, GroupLayout.PREFERRED_SIZE, 30, GroupLayout.PREFERRED_SIZE)))
# from java.awt.Dimension import Dimension
# from java.awt.GridLayout import GridLayout
# from javax.swing.GroupLayout import GroupLayout
# from javax.swing.LayoutStyle import LayoutStyle


