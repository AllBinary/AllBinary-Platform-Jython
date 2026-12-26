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
# package org.allbinary.input.automation.actions.script.condition.processors

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.input.automation.actions.script.ProfileActionScriptItem import ProfileActionScriptItem
from ab.org.allbinary.input.automation.actions.script.condition.processors.ProfileActionScriptProcessorInterface import ProfileActionScriptProcessorInterface


@java_inherited_overloads
class BasicProfileActionScriptProcessor(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(ProfileActionScriptItem, ProfileActionScriptProcessorInterface))

    def __init__(self, *args):
        if len(args) == 2:
            BasicProfileActionScriptProcessor._constructor2(self, *args)
        elif len(args) == 1:
            BasicProfileActionScriptProcessor._constructor1(self, *args)
    

    @java_hints(label="str", node="Node")
    def _constructor2(self, label, node):
        from ab.org.w3c.dom.Node import Node
        super(BasicProfileActionScriptProcessor, self).__init__(label, node)
    

    @java_hints(label="str")
    def _constructor1(self, label):
        super(BasicProfileActionScriptProcessor, self).__init__(label)
    

    @java_hints(actionEvent="ActionEvent")
    def actionPerformed(self, actionEvent):
        from ab.org.allbinary.input.automation.actions.script.JTreeInterfaceFactory import JTreeInterfaceFactory
        from ab.org.allbinary.input.automation.actions.script.condition.ProfileActionScriptConditionInterface import ProfileActionScriptConditionInterface
        java_super_call(super(BasicProfileActionScriptProcessor, self), "actionPerformed", actionEvent)
        if java_compare_to(actionEvent.getActionCommand(), self.DELETE) == 0:
            if isinstance(self.getParent(), ProfileActionScriptConditionInterface):
                profileActionScriptConditionInterface = self.getParent()
                profileActionScriptConditionInterface.removeProcessor(self)
                JTreeInterfaceFactory.getInstance().getJTreeInterface().updateJTree()
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.input.automation.actions.script.condition.processors.GenericProfileActionScriptProcessorData import GenericProfileActionScriptProcessorData
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(GenericProfileActionScriptProcessorData.NAME)
        return node
# from java.awt.event.ActionEvent import ActionEvent
# from org.allbinary.input.automation.actions.script.JTreeInterfaceFactory import JTreeInterfaceFactory
# from org.allbinary.input.automation.actions.script.condition.ProfileActionScriptConditionInterface import ProfileActionScriptConditionInterface
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


