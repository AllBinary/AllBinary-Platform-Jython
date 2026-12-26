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
# package org.allbinary.graphics.j2me.workarea.tools.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class MyGraphicItemEventSource(object):

    def _init_fields(self):
        if "command" not in vars(self): self.command = None
        if "treeNode" not in vars(self): self.treeNode = None
        self.angle = 0.0

    def __init__(self, *args):
        if len(args) == 2:
            MyGraphicItemEventSource._constructor2(self, *args)
        elif len(args) == 3:
            MyGraphicItemEventSource._constructor3(self, *args)
    

    @java_hints(command="str", treeNode="MutableTreeNode")
    def _constructor2(self, command, treeNode):
        MyGraphicItemEventSource._init_fields(self)
        self.command = command
        self.treeNode = treeNode
    

    @java_hints(command="str", angle="float", treeNode="MutableTreeNode")
    def _constructor3(self, command, angle, treeNode):
        MyGraphicItemEventSource._init_fields(self)
        self.command = command
        self.treeNode = treeNode
        self.setAngle(angle)
    

    def getCommand(self):
        return self.command
    

    def getTreeNode(self):
        return self.treeNode
    

    def getAngle(self):
        return self.angle
    

    @java_hints(angle="float")
    def setAngle(self, angle):
        self.angle = angle
# from javax.swing.tree.MutableTreeNode import MutableTreeNode


