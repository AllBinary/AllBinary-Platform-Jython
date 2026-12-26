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
    

    @java_hints(before="str", width="str", height="str", after="str")
    def __init__(self, before, width, height, after):
        HtmlCell._java_defaults(self)
        super(HtmlCell, self).__init__()
        HtmlCell._init_fields(self)
        self.before = java_new_string(before)
        self.after = java_new_string(after)
        self.height = java_new_string(height)
        self.width = java_new_string(width)
        self.addAttribute(self.HEIGHT, self.height)
        self.addAttribute(self.WIDTH, self.width)
    

    @java_hints(body="str")
    def addText(self, body):
        self.body = body
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringUtil = StringUtil.getInstance()
        result = stringUtil.EMPTY_STRING
        attributeKeys = self.otherAttributes.keySet().toArray()
        attributeSize = len(attributeKeys)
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
        result = result if result is not None else "null"; result += java_str(self.body)
        result = result if result is not None else "null"; result += java_str(self.ENDTAG)
        result = result if result is not None else "null"; result += java_str(self.after)
        return result

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringUtil import StringUtil


