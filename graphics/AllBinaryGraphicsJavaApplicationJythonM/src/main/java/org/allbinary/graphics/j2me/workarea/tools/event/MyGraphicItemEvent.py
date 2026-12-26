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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.util.EventObject import EventObject


@java_inherited_overloads
class MyGraphicItemEvent(EventObject):
    

    @java_hints(source="object")
    def __init__(self, source):
        super(MyGraphicItemEvent, self).__init__(source)
    

    def getSource(self):
        return java_super_call(super(MyGraphicItemEvent, self), "getSource")
    

    def toString(self):
        return java_super_call(super(MyGraphicItemEvent, self), "toString")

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


