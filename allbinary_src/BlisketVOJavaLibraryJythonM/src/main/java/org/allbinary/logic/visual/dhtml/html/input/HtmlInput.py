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
# package org.allbinary.logic.visual.dhtml.html.input

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.visual.dhtml.html.HtmlTag import HtmlTag


@java_inherited_overloads
class HtmlInput(HtmlTag):
    def _java_defaults(self):
        vars(self).setdefault("END", None)
        vars(self).setdefault("STARTINPUT", None)
        vars(self).setdefault("ENDINPUT", None)
        vars(self).setdefault("TYPE", None)
        vars(self).setdefault("NAME", None)
        vars(self).setdefault("before", None)
        vars(self).setdefault("type_", None)
        vars(self).setdefault("name", None)
        vars(self).setdefault("after", None)

    def _init_fields(self):
        self.END = ">"
        self.STARTINPUT = "<INPUT "
        self.ENDINPUT = "</INPUT>"
        self.TYPE = "TYPE=\""
        self.NAME = "NAME=\""
        if "before" not in vars(self): self.before = None
        if "type_" not in vars(self): self.type_ = None
        if "name" not in vars(self): self.name = None
        if "after" not in vars(self): self.after = None
    

    @java_hints(before="str", type_="str", name="str", after="str")
    def __init__(self, before, type_, name, after):
        HtmlInput._java_defaults(self)
        super(HtmlInput, self).__init__()
        HtmlInput._init_fields(self)
        self.before = before
        self.type_ = type_
        self.name = name
        self.after = after
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringUtil = StringUtil.getInstance()
        result = stringUtil.EMPTY_STRING
        attributeKeys = self.otherAttributes.keySet().toArray()
        attributeSize = len(attributeKeys)
        result = self.before
        result = result if result is not None else "null"; result += java_str(self.STARTINPUT)
        result = result if result is not None else "null"; result += java_str(self.TYPE)
        result = result if result is not None else "null"; result += java_str(self.type_)
        result = result if result is not None else "null"; result += "\" "
        result = result if result is not None else "null"; result += java_str(self.NAME)
        result = result if result is not None else "null"; result += java_str(self.name)
        result = result if result is not None else "null"; result += "\" "
        for i in range(0, attributeSize):
            key = attributeKeys[i]
            value = self.otherAttributes.get(key)
            if value is not None and java_compare_to(value, stringUtil.EMPTY_STRING) != 0:
                result = result if result is not None else "null"; result += java_str(key)
                result = result if result is not None else "null"; result += "=\""
                result = result if result is not None else "null"; result += java_str(value)
                result = result if result is not None else "null"; result += "\" "
        result = result if result is not None else "null"; result += java_str(self.END)
        result = result if result is not None else "null"; result += java_str(self.ENDINPUT)
        result = result if result is not None else "null"; result += java_str(self.after)
        return result

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringUtil import StringUtil


