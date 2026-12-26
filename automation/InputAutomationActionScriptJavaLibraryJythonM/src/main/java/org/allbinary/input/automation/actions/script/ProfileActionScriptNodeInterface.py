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
# from javax.swing.tree.MutableTreeNode import MutableTreeNode
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


# Java interface
@java_inherited_overloads
class ProfileActionScriptNodeInterface(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(DomNodeInterface, MutableTreeNode))
    

    @java_hints(profileActionConditionInterface="ProfileActionScriptNodeInterface")
    def addCondition(self, profileActionConditionInterface):
        raise NotImplementedError()
    

    @java_hints(profileActionConditionInterface="ProfileActionScriptNodeInterface")
    def removeCondition(self, profileActionConditionInterface):
        raise NotImplementedError()


