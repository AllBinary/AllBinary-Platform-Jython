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
# package org.allbinary.logic.visual.transform.template.customizer.includes.style.css.template.retail

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
from ab.org.allbinary.logic.control.validate.ValidationInterface import ValidationInterface
from ab.org.allbinary.logic.visual.transform.template.customizer.includes.style.css.template.retail.CssStyleValidation import CssStyleValidation


@java_inherited_overloads
class EditCssStyleValidation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(CssStyleValidation, ValidationInterface, DomNodeInterface))

    def __init__(self, *args):
        if len(args) == 0:
            EditCssStyleValidation._constructor0(self, *args)
        elif len(args) == 1:
            EditCssStyleValidation.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "Document" for base in type(args[0]).__mro__)):
            EditCssStyleValidation._constructor1_1(self, *args)
        else:
            EditCssStyleValidation._constructor1_2(self, *args)
    

    def _constructor0(self):
        super(EditCssStyleValidation, self).__init__()
    

    @java_hints(document="Document")
    def _constructor1_1(self, document):
        from ab.org.w3c.dom.Document import Document
        super(EditCssStyleValidation, self).__init__(document)
    

    @java_hints(hashMap="HashMap")
    def _constructor1_2(self, hashMap):
        from ab.java.util.HashMap import HashMap
        super(EditCssStyleValidation, self).__init__(hashMap)
    

    def isValid(self):
        return java_super_call(super(EditCssStyleValidation, self), "isValid")
    

    def validationInfo(self):
        return java_super_call(super(EditCssStyleValidation, self), "validationInfo")
    

    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    @java_hints(document="Document")
    def toValidationInfoNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return None
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.logic.visual.dhtml.style.StyleData import StyleData
        from ab.org.allbinary.logic.visual.dhtml.style.StylesData import StylesData
        from ab.org.allbinary.logic.visual.dhtml.style.color.ColorsView import ColorsView
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(StylesData.getInstance().NAME)
        styleNode = document.createElement(StyleData.getInstance().NAME)
        node.appendChild(styleNode)
        styleNode.appendChild(ColorsView().toXmlNode(document))
        size = self.cssStyleElementVector.size()
        for i in range(0, size):
            styleDomNodeInterface = self.cssStyleElementVector.get(i)
            styleNode.appendChild(styleDomNodeInterface.toXmlNode(document))
        return node
# from java.util.HashMap import HashMap
# from org.allbinary.logic.visual.dhtml.style.StyleData import StyleData
# from org.allbinary.logic.visual.dhtml.style.StylesData import StylesData
# from org.allbinary.logic.visual.dhtml.style.color.ColorsView import ColorsView
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


