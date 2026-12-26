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
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.visual.dhtml.html.input.HtmlValueInput import HtmlValueInput


@java_inherited_overloads
class HtmlLengthInput(HtmlValueInput):
    def _java_defaults(self):
        vars(self).setdefault("MAXLENGTH", None)
        vars(self).setdefault("SIZE", None)
        vars(self).setdefault("length", None)
        vars(self).setdefault("size", None)

    def _init_fields(self):
        self.MAXLENGTH = "MAXLENGTH"
        self.SIZE = "SIZE"
        if "length" not in vars(self): self.length = None
        if "size" not in vars(self): self.size = None
    

    @java_hints(before="str", type_="str", name="str", value="str", after="str")
    def __init__(self, before, type_, name, value, after):
        HtmlLengthInput._java_defaults(self)
        super(HtmlLengthInput, self).__init__(before, type_, name, value, after)
        HtmlLengthInput._init_fields(self)
    

    @java_hints(length="int")
    def setMaxLength(self, length):
        self.length = java_new_string(unicode(length))
        self.addAttribute(self.MAXLENGTH, self.length)
    

    @java_hints(size="int")
    def setSize(self, size):
        self.size = java_new_string(unicode(size))
        self.addAttribute(self.MAXLENGTH, self.size)


