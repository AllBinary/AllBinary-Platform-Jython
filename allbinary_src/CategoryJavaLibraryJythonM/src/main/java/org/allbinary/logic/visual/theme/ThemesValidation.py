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
# package org.allbinary.logic.visual.theme

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
from ab.org.allbinary.logic.control.validate.Validation import Validation


@java_inherited_overloads
class ThemesValidation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Validation, DomNodeInterface))
    def _java_defaults(self):
        vars(self).setdefault("themeVector", None)

    def _init_fields(self):
        if "themeVector" not in vars(self): self.themeVector = None

    def __init__(self, *args):
        if len(args) == 0:
            ThemesValidation._constructor0(self, *args)
        elif len(args) == 1:
            ThemesValidation.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "Node" for base in type(args[0]).__mro__)):
            ThemesValidation._constructor1_1(self, *args)
        else:
            ThemesValidation._constructor1_2(self, *args)
    

    def _constructor0(self):
        ThemesValidation._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        super(ThemesValidation, self).__init__()
        ThemesValidation._init_fields(self)
        self.themeVector = BasicArrayListD()
    

    @java_hints(node="Node")
    def _constructor1_1(self, node):
        ThemesValidation._java_defaults(self)
        from ab.org.w3c.dom.Node import Node
        super(ThemesValidation, self).__init__()
        ThemesValidation._init_fields(self)
    

    @java_hints(hashMap="HashMap")
    def _constructor1_2(self, hashMap):
        ThemesValidation._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        super(ThemesValidation, self).__init__()
        ThemesValidation._init_fields(self)
    

    def isValid(self):
        return True
    

    def validationInfo(self):
        return None
    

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
        from ab.org.allbinary.logic.visual.theme.ThemesData import ThemesData
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(ThemesData.getInstance().NAME)
        size = self.themeVector.size()
        for i in range(0, size):
            themeDomNodeInterface = self.themeVector.get(i)
            node.appendChild(themeDomNodeInterface.toXmlNode(document))
        return node
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


