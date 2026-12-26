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
# package org.allbinary.input.automation.module.actions.script.condition.processors.output

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.input.automation.actions.script.condition.processors.BasicProfileActionScriptProcessor import BasicProfileActionScriptProcessor
from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ProfileActionScriptOutputInterface import ProfileActionScriptOutputInterface


@java_inherited_overloads
class BasicProfileActionScriptOutput(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicProfileActionScriptProcessor, ProfileActionScriptOutputInterface))

    def __init__(self, *args):
        if len(args) == 2:
            BasicProfileActionScriptOutput._constructor2(self, *args)
        elif len(args) == 1:
            BasicProfileActionScriptOutput._constructor1(self, *args)
    

    @java_hints(label="str", node="Node")
    def _constructor2(self, label, node):
        from ab.org.w3c.dom.Node import Node
        super(BasicProfileActionScriptOutput, self).__init__(label, node)
    

    @java_hints(label="str")
    def _constructor1(self, label):
        super(BasicProfileActionScriptOutput, self).__init__(label)
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.GenericProfileActionScriptOutputData import GenericProfileActionScriptOutputData
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(GenericProfileActionScriptOutputData.NAME)
        return node
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


