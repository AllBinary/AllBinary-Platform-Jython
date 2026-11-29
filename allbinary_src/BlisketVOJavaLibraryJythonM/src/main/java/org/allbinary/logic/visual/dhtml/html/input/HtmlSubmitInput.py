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
from ab.org.allbinary.logic.visual.dhtml.html.input.HtmlValueInput import HtmlValueInput


@java_inherited_overloads
class HtmlSubmitInput(HtmlValueInput):
    

    def __init__(self, before, name, value, after):
        from ab.org.allbinary.logic.visual.dhtml.html.input.HtmlInputData import HtmlInputData
        super(HtmlSubmitInput, self).__init__(before, HtmlInputData.getInstance().SUBMIT, name, value, after)


