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
# package org.allbinary.logic.visual.dhtml.html

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class HtmlForm(object):

    def _init_fields(self):
        self.FORMBEGIN = "<form "
        self.END = ">"
        self.FORMEND = "</form>"
        self.ACTION = "ACTION=\""
        self.GET = "GET\""
        self.POST = "POST\""
        self.METHODS = [self.GET, self.POST]
        self.METHOD = "METHOD=\""
        if "method" not in vars(self): self.method = None
        if "action" not in vars(self): self.action = None
        if "inputs" not in vars(self): self.inputs = None
    

    @java_hints(action="str")
    def __init__(self, action):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        HtmlForm._init_fields(self)
        self.action = action
        self.inputs = BasicArrayListD()
    

    def setPost(self):
        self.method = self.POST
    

    def setGet(self):
        self.method = self.GET
    

    @java_hints(htmlInput="HtmlInput")
    def addInput(self, htmlInput):
        from ab.org.allbinary.logic.visual.dhtml.html.input.HtmlInput import HtmlInput
        self.inputs.add(htmlInput)
    

    @java_hints(htmlTable="HtmlTable")
    def addTable(self, htmlTable):
        from ab.org.allbinary.logic.visual.dhtml.html.table.HtmlTable import HtmlTable
        self.inputs.add(htmlTable)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringUtil = StringUtil.getInstance()
        result = stringUtil.EMPTY_STRING
        inputArray = self.inputs.toArray()
        inputSize = len(inputArray)
        result = self.FORMBEGIN
        result = result if result is not None else "null"; result += java_str(self.METHOD)
        result = result if result is not None else "null"; result += java_str(self.method)
        result = result if result is not None else "null"; result += "\" "
        result = result if result is not None else "null"; result += java_str(self.ACTION)
        result = result if result is not None else "null"; result += java_str(self.action)
        result = result if result is not None else "null"; result += "\" "
        result = result if result is not None else "null"; result += java_str(self.END)
        for i in range(0, inputSize):
            result = result if result is not None else "null"; result += java_str(unicode(inputArray[i]))
            result = result if result is not None else "null"; result += " "
        result = result if result is not None else "null"; result += java_str(self.FORMEND)
        return result

    def __str__(self):
        return self.toString()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.visual.dhtml.html.input.HtmlInput import HtmlInput
# from org.allbinary.logic.visual.dhtml.html.table.HtmlTable import HtmlTable


