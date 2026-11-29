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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.visual.dhtml.html.input.HtmlInput import HtmlInput


@java_inherited_overloads
class HtmlValueInput(HtmlInput):
    def _java_defaults(self):
        vars(self).setdefault("value", None)
        vars(self).setdefault("VALUE", None)

    def _init_fields(self):
        if "value" not in vars(self): self.value = None
        self.VALUE = "VALUE"
    

    def __init__(self, before, type_, name, value, after):
        HtmlValueInput._java_defaults(self)
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        super(HtmlValueInput, self).__init__(before, type_, name, after)
        HtmlValueInput._init_fields(self)
        stringUtil = StringUtil.getInstance()
        self.value = stringUtil.EMPTY_STRING
        self.addAttribute(self.VALUE, value)
# from org.allbinary.logic.string.StringUtil import StringUtil


