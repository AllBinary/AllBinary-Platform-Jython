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
# package org.allbinary.business.context.configuration

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ContextConfigurationInterfaceFactory(object):
    instance = None
    

    @staticmethod
    def getInstance_j0():
        return ContextConfigurationInterfaceFactory.instance
    

    def __init__(self):
        pass
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(document="Document")
    def getInstance_j1_1(self, document):
        from ab.org.allbinary.business.context.configuration.ContextConfigurationData import ContextConfigurationData
        from ab.org.allbinary.business.context.configuration.ContextConfigurationView import ContextConfigurationView
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        contextConfigurationData = ContextConfigurationData.getInstance()
        contextConfigurationNode = DomSearchHelper.getNode(contextConfigurationData.NAME, document.getChildNodes())
        return ContextConfigurationView(contextConfigurationNode).getContextConfigurationInterface()
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(contextName="str")
    def getInstance_j1_2(self, contextName):
        from ab.org.allbinary.business.context.configuration.ContextConfigurationPathUtil import ContextConfigurationPathUtil
        from ab.org.allbinary.business.context.configuration.ContextConfigurationData import ContextConfigurationData
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.w3c.dom.Document import Document
        abPath = ContextConfigurationPathUtil.getAbPath(contextName)
        contextConfigurationData = ContextConfigurationData.getInstance()
        documentString = CryptFileReader(contextConfigurationData.UNCRYPTED_EXTENSION, contextConfigurationData.ENCRYPTED_EXTENSION).get(abPath)
        document = getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(documentString)
        return (getattr(self, "getInstance_j1_1", self.getInstance) if type(self).__name__ == "ContextConfigurationInterfaceFactory" else self.getInstance)(document)

    def getInstance(self=None, *args):
        if self is None and not args: return ContextConfigurationInterfaceFactory.getInstance_j0()
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "Document" for base in type(args[0]).__mro__)):
            return ContextConfigurationInterfaceFactory.__dict__["getInstance_j1_1"].__get__(self, ContextConfigurationInterfaceFactory)(*args)
        if len(args) == 1:
            return ContextConfigurationInterfaceFactory.__dict__["getInstance_j1_2"].__get__(self, ContextConfigurationInterfaceFactory)(*args)
        implementation = ContextConfigurationInterfaceFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ContextConfigurationInterfaceFactory)(*args)
        return super(ContextConfigurationInterfaceFactory, self).getInstance(*args)
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


def _ContextConfigurationInterfaceFactory_instance():
    return ContextConfigurationInterfaceFactory()

lazy_static(ContextConfigurationInterfaceFactory, "instance", _ContextConfigurationInterfaceFactory_instance)

