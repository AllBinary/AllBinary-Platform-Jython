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
# package org.allbinary.business.time.created

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class TimeCreatedView(DomNodeInterface):

    def _init_fields(self):
        if "timeCreated" not in vars(self): self.timeCreated = None

    def __init__(self, *args):
        if len(args) == 1:
            TimeCreatedView.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "TimeCreated" for base in type(args[0]).__mro__)):
            TimeCreatedView._constructor1_1(self, *args)
        else:
            TimeCreatedView._constructor1_2(self, *args)
    

    @java_hints(timeCreated="TimeCreated")
    def _constructor1_1(self, timeCreated):
        TimeCreatedView._init_fields(self)
        self.setTimeCreated(timeCreated)
    

    @java_hints(node="Node")
    def _constructor1_2(self, node):
        from ab.org.allbinary.business.time.created.TimeCreated import TimeCreated
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.w3c.dom.Node import Node
        TimeCreatedView._init_fields(self)
        self.setTimeCreated(TimeCreated(DomNodeHelper.getTextNodeValue(node)))
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return ModDomHelper.createTextNode(document, EntryData.getInstance().TIMECREATED, unicode(self.getTimeCreated()))
    

    def getTimeCreated(self):
        return self.timeCreated
    

    @java_hints(timeCreated="TimeCreated")
    def setTimeCreated(self, timeCreated):
        self.timeCreated = timeCreated
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


