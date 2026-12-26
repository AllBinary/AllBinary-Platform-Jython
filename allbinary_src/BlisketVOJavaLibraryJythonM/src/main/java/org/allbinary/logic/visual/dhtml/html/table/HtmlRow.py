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
# package org.allbinary.logic.visual.dhtml.html.table

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.visual.dhtml.html.HtmlTag import HtmlTag


@java_inherited_overloads
class HtmlRow(HtmlTag):
    def _java_defaults(self):
        vars(self).setdefault("END", None)
        vars(self).setdefault("START", None)
        vars(self).setdefault("ENDTAG", None)
        vars(self).setdefault("numberOfColumns", 0)
        vars(self).setdefault("before", None)
        vars(self).setdefault("after", None)
        vars(self).setdefault("htmlCellsVector", None)

    def _init_fields(self):
        self.END = ">"
        self.START = "<tr "
        self.ENDTAG = "</tr>"
        self.numberOfColumns = 0
        if "before" not in vars(self): self.before = None
        if "after" not in vars(self): self.after = None
        if "htmlCellsVector" not in vars(self): self.htmlCellsVector = None
    

    @java_hints(before="str", after="str")
    def __init__(self, before, after):
        HtmlRow._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        super(HtmlRow, self).__init__()
        HtmlRow._init_fields(self)
        self.before = java_new_string(before)
        self.after = java_new_string(after)
        self.htmlCellsVector = BasicArrayListD()
    

    @java_hints(htmlCell="HtmlCell")
    def addCell(self, htmlCell):
        self.htmlCellsVector.add(htmlCell)
        self.numberOfColumns = self.numberOfColumns + 1 if self.numberOfColumns != 2147483647 else -2147483648
    

    def getNumberOfColumns(self):
        return self.numberOfColumns
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringUtil = StringUtil.getInstance()
        result = stringUtil.EMPTY_STRING
        attributeKeys = self.otherAttributes.keySet().toArray()
        attributeSize = len(attributeKeys)
        cellSize = self.htmlCellsVector.size()
        result = self.before
        result = result if result is not None else "null"; result += java_str(self.START)
        result = result if result is not None else "null"; result += " "
        for i in range(0, attributeSize):
            key = attributeKeys[i]
            value = self.otherAttributes.get(key)
            if value is not None and java_compare_to(value, stringUtil.EMPTY_STRING) != 0:
                result = result if result is not None else "null"; result += java_str(key)
                result = result if result is not None else "null"; result += "=\""
                result = result if result is not None else "null"; result += java_str(value)
                result = result if result is not None else "null"; result += "\" "
        result = result if result is not None else "null"; result += java_str(self.END)
        for i in range(0, cellSize):
            result = result if result is not None else "null"; result += java_str(unicode(self.htmlCellsVector.get(i)))
            result = result if result is not None else "null"; result += " "
        result = result if result is not None else "null"; result += java_str(self.ENDTAG)
        result = result if result is not None else "null"; result += java_str(self.after)
        return result

    def __str__(self):
        return self.toString()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringUtil import StringUtil


