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
# package org.allbinary.graphics.j2me.workarea.canvas.event

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.util.EventObject import EventObject


@java_inherited_overloads
class MyCanvasEvent(EventObject):
    

    def __init__(self, source):
        super(MyCanvasEvent, self).__init__(source)
    

    def getSource(self):
        return java_super_call(super(MyCanvasEvent, self), "getSource")
    

    def toString(self):
        return java_super_call(super(MyCanvasEvent, self), "toString")

    def __str__(self):
        return self.toString()
    

    def getCommand(self):
        myEventSource = self.getSource()
        return myEventSource.getCommand()
    

    def getTreeNode(self):
        myEventSource = self.getSource()
        return myEventSource.getTreeNode()
    

    def getAngle(self):
        myEventSource = self.getSource()
        return myEventSource.getAngle()
# from javax.swing.tree.MutableTreeNode import MutableTreeNode


