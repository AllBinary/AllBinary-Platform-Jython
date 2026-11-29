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
# package org.allbinary.logic.visual.dhtml.style.css.property.font

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.visual.dhtml.style.css.property.CssPropertyView import CssPropertyView


@java_inherited_overloads
class FontFamilyView(CssPropertyView):

    def __init__(self, *args):
        if len(args) == 0:
            FontFamilyView._constructor0(self, *args)
        elif len(args) == 1:
            FontFamilyView._constructor1(self, *args)
    

    def _constructor0(self):
        from ab.org.allbinary.logic.visual.dhtml.style.css.property.font.FontFamilyData import FontFamilyData
        from ab.org.allbinary.logic.visual.dhtml.style.css.property.CssProperty import CssProperty
        super(FontFamilyView, self).__init__(CssProperty(FontFamilyData.getInstance().VALUE))
    

    def _constructor1(self, node):
        from ab.org.allbinary.logic.visual.dhtml.style.css.property.CssProperty import CssProperty
        from ab.org.w3c.dom.Node import Node
        super(FontFamilyView, self).__init__(CssProperty(node))
# from org.allbinary.logic.visual.dhtml.style.css.property.CssProperty import CssProperty
# from org.w3c.dom.Node import Node


