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
# package org.allbinary.logic.visual.dhtml.html.select

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.visual.dhtml.html.HtmlTag import HtmlTag


@java_inherited_overloads
class HtmlSelect(HtmlTag):
    def _java_defaults(self):
        vars(self).setdefault("END", None)
        vars(self).setdefault("STARTSELECT", None)
        vars(self).setdefault("ENDSELECT", None)
        vars(self).setdefault("SIZE", None)
        vars(self).setdefault("NAME", None)
        vars(self).setdefault("STARTOPTION", None)
        vars(self).setdefault("SELETED", None)
        vars(self).setdefault("ENDOPTION", None)
        vars(self).setdefault("before", None)
        vars(self).setdefault("name", None)
        vars(self).setdefault("after", None)
        vars(self).setdefault("size", None)
        vars(self).setdefault("selected", None)
        vars(self).setdefault("options", None)
        vars(self).setdefault("multiple", None)
        vars(self).setdefault("isMultipleSelect", False)

    def _init_fields(self):
        self.END = ">"
        self.STARTSELECT = "<SELECT "
        self.ENDSELECT = "</SELECT>"
        self.SIZE = "SIZE=\""
        self.NAME = "NAME=\""
        self.STARTOPTION = "<OPTION"
        self.SELETED = "SELECTED"
        self.ENDOPTION = "</OPTION>"
        if "before" not in vars(self): self.before = None
        if "name" not in vars(self): self.name = None
        if "after" not in vars(self): self.after = None
        if "size" not in vars(self): self.size = None
        if "selected" not in vars(self): self.selected = None
        if "options" not in vars(self): self.options = None
        self.multiple = "multiple"
        self.isMultipleSelect = False
    

    @java_hints(before="str", size="str", name="str", after="str")
    def __init__(self, before, size, name, after):
        HtmlSelect._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        super(HtmlSelect, self).__init__()
        HtmlSelect._init_fields(self)
        self.before = before
        self.size = size
        self.name = name
        self.after = after
        self.options = BasicArrayListD()
    

    @java_hints(key="str")
    def addOption(self, key):
        self.options.add(key)
    

    @java_hints(fileName="str")
    def addOptions(self, fileName):
        from ab.org.allbinary.logic.io.LineReader import LineReader
        try:
            lineReader = LineReader(fileName)
            while java_predicate(lineReader, "hasNext"):
                option = lineReader.next()
                self.addOption(option)
        except Exception as e:
            self.addOption("Error")
    

    @java_hints(selected="str")
    def setSelected(self, selected):
        self.selected = selected
    

    def isMultiple(self):
        return self.isMultipleSelect
    

    @java_hints(value="bool")
    def setMultiple(self, value):
        self.isMultipleSelect = value
    

    def getOptions(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringUtil = StringUtil.getInstance()
        result = stringUtil.EMPTY_STRING
        optionsArray = self.options.toArray()
        optionsSize = len(optionsArray)
        for i in range(0, optionsSize):
            value = optionsArray[i]
            if value is not None and java_compare_to(value, stringUtil.EMPTY_STRING) != 0:
                result = result if result is not None else "null"; result += java_str(self.STARTOPTION)
                result = result if result is not None else "null"; result += java_str(self.END)
                result = result if result is not None else "null"; result += java_str(value)
                result = result if result is not None else "null"; result += java_str(self.ENDOPTION)
        return result
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringUtil = StringUtil.getInstance()
        result = stringUtil.EMPTY_STRING
        attributeKeys = self.otherAttributes.keySet().toArray()
        attributeSize = len(attributeKeys)
        result = self.before
        result = result if result is not None else "null"; result += java_str(self.STARTSELECT)
        result = result if result is not None else "null"; result += java_str(self.NAME)
        result = result if result is not None else "null"; result += java_str(self.name)
        result = result if result is not None else "null"; result += "\" "
        result = result if result is not None else "null"; result += java_str(self.SIZE)
        result = result if result is not None else "null"; result += java_str(self.size)
        result = result if result is not None else "null"; result += "\" "
        for i in range(0, attributeSize):
            key = attributeKeys[i]
            value = self.otherAttributes.get(key)
            if value is not None and java_compare_to(value, stringUtil.EMPTY_STRING) != 0:
                result = result if result is not None else "null"; result += java_str(key)
                result = result if result is not None else "null"; result += "=\""
                result = result if result is not None else "null"; result += java_str(value)
                result = result if result is not None else "null"; result += "\" "
        if java_predicate(self, "isMultiple"):
            result += " " + (self.multiple if self.multiple is not None else "null") + " "
        result = result if result is not None else "null"; result += java_str(self.END)
        result = result if result is not None else "null"; result += java_str(self.getOptions())
        result = result if result is not None else "null"; result += java_str(self.ENDSELECT)
        result = result if result is not None else "null"; result += java_str(self.after)
        return result

    def __str__(self):
        return self.toString()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.io.LineReader import LineReader
# from org.allbinary.logic.string.StringUtil import StringUtil


