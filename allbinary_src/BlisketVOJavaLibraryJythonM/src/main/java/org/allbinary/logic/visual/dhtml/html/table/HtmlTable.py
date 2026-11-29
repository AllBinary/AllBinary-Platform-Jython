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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.visual.dhtml.html.HtmlTag import HtmlTag


@java_inherited_overloads
class HtmlTable(HtmlTag):
    def _java_defaults(self):
        vars(self).setdefault("END", None)
        vars(self).setdefault("START", None)
        vars(self).setdefault("ENDTAG", None)
        vars(self).setdefault("CLASS", None)
        vars(self).setdefault("DIRECTION", None)
        vars(self).setdefault("ID", None)
        vars(self).setdefault("LANG", None)
        vars(self).setdefault("UNITS", None)
        vars(self).setdefault("BORDER", None)
        vars(self).setdefault("CELLPADDING", None)
        vars(self).setdefault("CELLSPACING", None)
        vars(self).setdefault("COLS", None)
        vars(self).setdefault("FLOAT", None)
        vars(self).setdefault("FRAME", None)
        vars(self).setdefault("RULES", None)
        vars(self).setdefault("STYLE", None)
        vars(self).setdefault("BORDERCOLLAPSE", None)
        vars(self).setdefault("numberOfColumns", 0)
        vars(self).setdefault("before", None)
        vars(self).setdefault("border", None)
        vars(self).setdefault("cellpadding", None)
        vars(self).setdefault("cellspacing", None)
        vars(self).setdefault("style", None)
        vars(self).setdefault("name", None)
        vars(self).setdefault("after", None)
        vars(self).setdefault("htmlRowsVector", None)

    def _init_fields(self):
        self.END = ">"
        self.START = "<table "
        self.ENDTAG = "</table>"
        self.CLASS = "class"
        self.DIRECTION = "dir"
        self.ID = "id"
        self.LANG = "lang"
        self.UNITS = "units"
        self.BORDER = "border"
        self.CELLPADDING = "cellpadding"
        self.CELLSPACING = "cellspacing"
        self.COLS = "cols"
        self.FLOAT = "float"
        self.FRAME = "frame"
        self.RULES = "rules"
        self.STYLE = "style"
        self.BORDERCOLLAPSE = "border-collapse: collapse"
        self.numberOfColumns = 0
        if "before" not in vars(self): self.before = None
        if "border" not in vars(self): self.border = None
        if "cellpadding" not in vars(self): self.cellpadding = None
        if "cellspacing" not in vars(self): self.cellspacing = None
        if "style" not in vars(self): self.style = None
        if "name" not in vars(self): self.name = None
        if "after" not in vars(self): self.after = None
        if "htmlRowsVector" not in vars(self): self.htmlRowsVector = None
    

    def __init__(self, before, cellpadding, cellspacing, after):
        HtmlTable._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        super(HtmlTable, self).__init__()
        HtmlTable._init_fields(self)
        self.before = before
        self.cellpadding = cellpadding
        self.cellspacing = cellspacing
        self.after = after
        self.htmlRowsVector = BasicArrayListD()
        self.addAttribute(self.BORDER, CommonPhoneStrings.getInstance().ZERO)
        self.addAttribute(self.CELLPADDING, self.cellpadding)
        self.addAttribute(self.CELLSPACING, self.cellspacing)
        self.addAttribute(self.STYLE, self.BORDERCOLLAPSE)
    

    def addRow(self, htmlRow):
        if self.numberOfColumns < htmlRow.getNumberOfColumns():
            self.numberOfColumns = htmlRow.getNumberOfColumns()
        self.htmlRowsVector.add(htmlRow)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringUtil = StringUtil.getInstance()
        result = stringUtil.EMPTY_STRING
        attributeKeys = self.otherAttributes.keySet().toArray()
        result = self.before
        result += unicode(self.START)
        result += " "
        for i in range(0, len(attributeKeys)):
            key = attributeKeys[i]
            value = self.otherAttributes.get(key)
            if value is not None and ((value > stringUtil.EMPTY_STRING) - (value < stringUtil.EMPTY_STRING)) != 0:
                result += unicode(key)
                result += "=\""
                result += unicode(value)
                result += "\" "
        result += unicode(self.END)
        size = self.htmlRowsVector.size()
        for i in range(0, size):
            result += unicode(unicode(self.htmlRowsVector.get(i)))
            result += " "
        result += unicode(self.ENDTAG)
        result += unicode(self.after)
        return result

    def __str__(self):
        return self.toString()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings


