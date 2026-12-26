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
from ab.org.allbinary.logic.visual.dhtml.html.input.HtmlLengthInput import HtmlLengthInput


@java_inherited_overloads
class HtmlPasswordInput(HtmlLengthInput):
    

    @java_hints(before="str", name="str", value="str", after="str")
    def __init__(self, before, name, value, after):
        from ab.org.allbinary.logic.visual.dhtml.html.input.HtmlInputData import HtmlInputData
        super(HtmlPasswordInput, self).__init__(before, HtmlInputData.getInstance().PASSWORD, name, value, after)
        self.setSize(int(32))
        self.setMaxLength(int(128))


