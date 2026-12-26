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
# package org.allbinary.input.automation.actions.script

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
# from java.awt.event.ActionListener import ActionListener
# from javax.swing.tree.DefaultMutableTreeNode import DefaultMutableTreeNode
from ab.org.allbinary.input.automation.actions.script.ProfileActionScriptItemInterface import ProfileActionScriptItemInterface


@java_inherited_overloads
class ProfileActionScriptItem(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(DefaultMutableTreeNode, ProfileActionScriptItemInterface, ActionListener))
    EDIT = "Edit"
    DELETE = "Delete"
    NEW_CONDITION = "New Condition"
    NEW_INPUT = "New Input"
    NEW_OUTPUT = "New Output"
    NEW_COLOR_AT = "Color At"
    NEW_TIME_INTERVAL = "Time Interval"
    NEW_ALWAYS = "Always On/Off"
    NEW_KEY_INPUT = "Key"
    NEW_MOUSE_INPUT = "Mouse"
    NEW_JOYSTICK_INPUT = "Joystick"
    NEW_IMAGE_OUTPUT = "Image"
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("jPopupMenu", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "jPopupMenu" not in vars(self): self.jPopupMenu = None

    def __init__(self, *args):
        if len(args) == 2:
            ProfileActionScriptItem._constructor2(self, *args)
        elif len(args) == 1:
            ProfileActionScriptItem._constructor1(self, *args)
    

    @java_hints(label="str", node="Node")
    def _constructor2(self, label, node):
        ProfileActionScriptItem._java_defaults(self)
        from ab.org.w3c.dom.Node import Node
        super(ProfileActionScriptItem, self).__init__(label)
        ProfileActionScriptItem._init_fields(self)
        self.init()
        self.logUtil.putF("Label: " + (label if label is not None else "null"), self, self.commonStrings.CONSTRUCTOR)
    

    @java_hints(label="str")
    def _constructor1(self, label):
        ProfileActionScriptItem._java_defaults(self)
        super(ProfileActionScriptItem, self).__init__(label)
        ProfileActionScriptItem._init_fields(self)
        self.init()
        self.logUtil.putF("Label: " + (label if label is not None else "null"), self, self.commonStrings.CONSTRUCTOR)
    

    def init(self):
        self.setJPopupMenu(JPopupMenu())
        jMenuItemEdit = JMenuItem(ProfileActionScriptItem.EDIT)
        jMenuItemDelete = JMenuItem(ProfileActionScriptItem.DELETE)
        jMenuItemEdit.addActionListener(self)
        jMenuItemDelete.addActionListener(self)
        self.getJPopupMenu().add(jMenuItemEdit)
        self.getJPopupMenu().add(jMenuItemDelete)
    

    # throws Exception
    @java_hints(frame="int")
    def process(self, frame):
        raise RuntimeError()
    

    def getJPopupMenu(self):
        return self.jPopupMenu
    

    def showDialog(self):
        raise RuntimeError()
    

    @java_hints(actionEvent="ActionEvent")
    def actionPerformed(self, actionEvent):
        if java_compare_to(actionEvent.getActionCommand(), ProfileActionScriptItem.EDIT) == 0:
            self.showDialog()
    

    @java_hints(jPopupMenu="JPopupMenu")
    def setJPopupMenu(self, jPopupMenu):
        self.jPopupMenu = jPopupMenu
# from java.awt.event.ActionEvent import ActionEvent
# from javax.swing.JPopupMenu import JPopupMenu
# from javax.swing.JMenuItem import JMenuItem
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Node import Node


