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
# package org.allbinary.logic.visual.dhtml.style.css.property

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class CssPropertyView(DomNodeInterface):

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
        if "cssProperty" not in vars(self): self.cssProperty = None

    def __init__(self, *args):
        if len(args) == 1:
            CssPropertyView.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or isinstance(args[0], basestring)):
            CssPropertyView._constructor1_1(self, *args)
        elif True and (args[0] is None or any(base.__name__ == "Node" for base in type(args[0]).__mro__)):
            CssPropertyView._constructor1_2(self, *args)
        else:
            CssPropertyView._constructor1_3(self, *args)
    

    def _constructor1_1(self, name):
        from ab.org.allbinary.logic.visual.dhtml.style.css.property.CssProperty import CssProperty
        CssPropertyView._init_fields(self)
        self.cssProperty = CssProperty(name)
    

    def _constructor1_2(self, node):
        from ab.org.allbinary.logic.visual.dhtml.style.css.property.CssProperty import CssProperty
        from ab.org.w3c.dom.Node import Node
        CssPropertyView._init_fields(self)
        self.cssProperty = CssProperty(node)
    

    def _constructor1_3(self, cssProperty):
        CssPropertyView._init_fields(self)
        self.cssProperty = cssProperty
    

    def getProperty(self):
        return self.cssProperty
    

    # throws Exception
    def toXmlNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return self.cssProperty.toXmlNode(document)
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


