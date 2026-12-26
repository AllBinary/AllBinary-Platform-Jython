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
# package org.allbinary.business.category

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.visual.transform.TransformInterface import TransformInterface
from ab.org.allbinary.business.category.CategoryView import CategoryView


@java_inherited_overloads
class CategoryComponent(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(CategoryView, TransformInterface))
    def _java_defaults(self):
        vars(self).setdefault("NO_TYPE", 0)

    def _init_fields(self):
        self.NO_TYPE = 0
    

    @java_hints(categoryInterface="CategoryInterface")
    def __init__(self, categoryInterface):
        CategoryComponent._java_defaults(self)
        super(CategoryComponent, self).__init__(categoryInterface)
        CategoryComponent._init_fields(self)
    

    def getTypeId(self):
        return self.NO_TYPE
    

    def getTransformDocumentInterface(self):
        from ab.org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface
        return None
    

    # throws Exception
    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return None
    

    @java_hints(viewDocumentInterface="TransformDocumentInterface")
    def setTransformDocumentInterface(self, viewDocumentInterface):
        from ab.org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface
        pass
    

    # throws Exception
    def toXmlDoc(self):
        from ab.org.allbinary.business.category.CategoryView import CategoryView
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.w3c.dom.Document import Document
        document = DomDocumentHelper.create()
        document.appendChild(CategoryView(self.getCategoryInterface()).toXmlNode(document))
        return document
    

    # throws Exception
    def view(self):
        return None
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.w3c.dom.Document import Document


