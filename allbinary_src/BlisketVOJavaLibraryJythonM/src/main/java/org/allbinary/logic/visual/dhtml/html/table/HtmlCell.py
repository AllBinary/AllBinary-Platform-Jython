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
class HtmlCell(HtmlTag):
    def _java_defaults(self):
        vars(self).setdefault("END", None)
        vars(self).setdefault("START", None)
        vars(self).setdefault("ENDTAG", None)
        vars(self).setdefault("HEIGHT", None)
        vars(self).setdefault("WIDTH", None)
        vars(self).setdefault("height", None)
        vars(self).setdefault("width", None)
        vars(self).setdefault("before", None)
        vars(self).setdefault("body", None)
        vars(self).setdefault("after", None)

    def _init_fields(self):
        self.END = ">"
        self.START = "<td "
        self.ENDTAG = "</td>"
        self.HEIGHT = "height"
        self.WIDTH = "width"
        if "height" not in vars(self): self.height = None
        if "width" not in vars(self): self.width = None
        if "before" not in vars(self): self.before = None
        if "body" not in vars(self): self.body = None
        if "after" not in vars(self): self.after = None
    

    def __init__(self, before, width, height, after):
        HtmlCell._java_defaults(self)
        super(HtmlCell, self).__init__()
        HtmlCell._init_fields(self)
        self.before = unicode(before)
        self.after = unicode(after)
        self.height = unicode(height)
        self.width = unicode(width)
        self.addAttribute(self.HEIGHT, self.height)
        self.addAttribute(self.WIDTH, self.width)
    

    def addText(self, body):
        self.body = body
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringUtil = StringUtil.getInstance()
        result = stringUtil.EMPTY_STRING
        attributeKeys = self.otherAttributes.keySet().toArray()
        attributeSize = len(attributeKeys)
        result = self.before
        result += unicode(self.START)
        result += " "
        for i in range(0, attributeSize):
            key = attributeKeys[i]
            value = self.otherAttributes.get(key)
            if value is not None and ((value > stringUtil.EMPTY_STRING) - (value < stringUtil.EMPTY_STRING)) != 0:
                result += unicode(key)
                result += "=\""
                result += unicode(value)
                result += "\" "
        result += unicode(self.END)
        result += unicode(self.body)
        result += unicode(self.ENDTAG)
        result += unicode(self.after)
        return result

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringUtil import StringUtil


