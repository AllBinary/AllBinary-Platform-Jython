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
# package org.allbinary.logic.visual.transform.info

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
from ab.org.allbinary.logic.visual.transform.info.TransformInfoDomNode import TransformInfoDomNode


@java_inherited_overloads
class TransformInfoDomNodeView(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(TransformInfoDomNode, DomNodeInterface))

    def __init__(self, *args):
        if len(args) == 2:
            TransformInfoDomNodeView.__jconstructor2(self, *args)
        elif len(args) == 1:
            TransformInfoDomNodeView.__jconstructor1(self, *args)

    def __jconstructor2(self, *args):
        if True and (args[0] is None or any(base.__name__ == "TransformInfoInterface" for base in type(args[0]).__mro__)) and (args[1] is None or isinstance(args[1], basestring)):
            TransformInfoDomNodeView._constructor2_1(self, *args)
        else:
            TransformInfoDomNodeView._constructor2_2(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "TransformInfoInterface" for base in type(args[0]).__mro__)):
            TransformInfoDomNodeView._constructor1_1(self, *args)
        else:
            TransformInfoDomNodeView._constructor1_2(self, *args)
    

    @java_hints(transformInfoInterface="TransformInfoInterface", mapping="str")
    def _constructor2_1(self, transformInfoInterface, mapping):
        super(TransformInfoDomNodeView, self).__init__(transformInfoInterface, mapping)
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def _constructor1_1(self, transformInfoInterface):
        super(TransformInfoDomNodeView, self).__init__(transformInfoInterface)
    

    @java_hints(name="str", mappedName="str")
    def _constructor2_2(self, name, mappedName):
        super(TransformInfoDomNodeView, self).__init__(name, mappedName)
    

    @java_hints(name="str")
    def _constructor1_2(self, name):
        super(TransformInfoDomNodeView, self).__init__(name, None)
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        from ab.org.w3c.dom.Attr import Attr
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.NamedNodeMap import NamedNodeMap
        from ab.org.w3c.dom.Node import Node
        transformInfoData = TransformInfoData.getInstance()
        subViewNode = document.createElement(transformInfoData.NAME)
        viewNameAttr = document.createAttribute(transformInfoData.NAME)
        viewNameAttr.setValue(self.getTransformInfoInterface().getName())
        componentNodeAttributes = subViewNode.getAttributes()
        componentNodeAttributes.setNamedItem(viewNameAttr)
        if self.getMappedName() is not None:
            mappedNameAttr = document.createAttribute(transformInfoData.MAPPED)
            mappedNameAttr.setValue(self.getMappedName())
            componentNodeAttributes.setNamedItem(mappedNameAttr)
        return subViewNode
# from org.w3c.dom.Attr import Attr
# from org.w3c.dom.Document import Document
# from org.w3c.dom.NamedNodeMap import NamedNodeMap
# from org.w3c.dom.Node import Node


