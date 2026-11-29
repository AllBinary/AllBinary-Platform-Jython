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
    

    def __init__(self, action):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        HtmlForm._init_fields(self)
        self.action = action
        self.inputs = BasicArrayListD()
    

    def setPost(self):
        self.method = self.POST
    

    def setGet(self):
        self.method = self.GET
    

    def addInput(self, htmlInput):
        from ab.org.allbinary.logic.visual.dhtml.html.input.HtmlInput import HtmlInput
        self.inputs.add(htmlInput)
    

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
        result += unicode(self.METHOD)
        result += unicode(self.method)
        result += "\" "
        result += unicode(self.ACTION)
        result += unicode(self.action)
        result += "\" "
        result += unicode(self.END)
        for i in range(0, inputSize):
            result += unicode(unicode(inputArray[i]))
            result += " "
        result += unicode(self.FORMEND)
        return result

    def __str__(self):
        return self.toString()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.visual.dhtml.html.input.HtmlInput import HtmlInput
# from org.allbinary.logic.visual.dhtml.html.table.HtmlTable import HtmlTable


