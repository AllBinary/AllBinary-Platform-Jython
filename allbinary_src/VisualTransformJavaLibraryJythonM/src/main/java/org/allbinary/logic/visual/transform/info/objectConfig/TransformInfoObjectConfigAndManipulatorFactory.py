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
# package org.allbinary.logic.visual.transform.info.objectConfig

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigAndManipulatorFactoryBase import TransformInfoObjectConfigAndManipulatorFactoryBase


@java_inherited_overloads
class TransformInfoObjectConfigAndManipulatorFactory(TransformInfoObjectConfigAndManipulatorFactoryBase):
    instance = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance_j0():
        return TransformInfoObjectConfigAndManipulatorFactory.instance
    

    def __init__(self):
        TransformInfoObjectConfigAndManipulatorFactory._java_defaults(self)
        super(TransformInfoObjectConfigAndManipulatorFactory, self).__init__()
        TransformInfoObjectConfigAndManipulatorFactory._init_fields(self)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(abeClientInformation="AbeClientInformationInterface", transformInfoInterface="TransformInfoInterface", objectConfigFileAbPath="AbPath")
    def getInstance_j3_1(self, abeClientInformation, transformInfoInterface, objectConfigFileAbPath):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            data = CryptFileReader(TransformInfoObjectConfigData.getInstance().UNCRYPTED_EXTENSION, TransformInfoObjectConfigData.getInstance().ENCRYPTED_EXTENSION).get(objectConfigFileAbPath)
            return (getattr(self, "getInstance_j3_2", self.getInstance) if type(self).__name__ == "TransformInfoObjectConfigAndManipulatorFactory" else self.getInstance)(abeClientInformation, transformInfoInterface, getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(data))
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put("Could Not Load Object Config", TransformInfoObjectConfigAndManipulatorFactory.getInstance_j0()
            , self.commonStrings.GET_INSTANCE, e)
            raise e
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", transformInfoInterface="TransformInfoInterface")
    def getInstance_j2(self, abeClientInformation, transformInfoInterface):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfig import TransformInfoObjectConfig
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.GenericStoreTransformInfoObjectConfig import GenericStoreTransformInfoObjectConfig
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringValidationUtil = StringValidationUtil.getInstance()
            if transformInfoInterface is not None and not (stringValidationUtil.isEmpty(transformInfoInterface.getStoreName())):
                return GenericStoreTransformInfoObjectConfig(abeClientInformation, transformInfoInterface)
            else:
                return TransformInfoObjectConfig(transformInfoInterface)
        except Exception as e:
            error = "Failed To Get Instance: "
            if transformInfoInterface is not None:
                error = (error if error is not None else "null") + (_js if [_js for _js in (transformInfoInterface.getName(),)][0] is not None else "null")
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORYERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, TransformInfoObjectConfigAndManipulatorFactory.getInstance_j0()
            , self.commonStrings.GET_INSTANCE, e)
            raise e
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(abeClientInformation="AbeClientInformationInterface", transformInfoInterface="TransformInfoInterface", document="Document")
    def getInstance_j3_2(self, abeClientInformation, transformInfoInterface, document):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfig import TransformInfoObjectConfig
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.GenericStoreTransformInfoObjectConfig import GenericStoreTransformInfoObjectConfig
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.w3c.dom.Document import Document
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringValidationUtil = StringValidationUtil.getInstance()
            if transformInfoInterface is not None and not (stringValidationUtil.isEmpty(transformInfoInterface.getStoreName())):
                return GenericStoreTransformInfoObjectConfig(abeClientInformation, transformInfoInterface, document)
            else:
                return TransformInfoObjectConfig(transformInfoInterface, document)
        except Exception as e:
            error = "Failed To Get Instance: "
            if transformInfoInterface is not None:
                error = (error if error is not None else "null") + (_js if [_js for _js in (transformInfoInterface.getName(),)][0] is not None else "null")
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORYERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, TransformInfoObjectConfigAndManipulatorFactory.getInstance_j0()
            , "getInstance(document)", e)
            raise e

    def getInstance(self=None, *args):
        if self is None and not args: return TransformInfoObjectConfigAndManipulatorFactory.getInstance_j0()
        if len(args) == 3 and True and (args[0] is None or any(base.__name__ == "AbeClientInformationInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "TransformInfoInterface" for base in type(args[1]).__mro__)) and (args[2] is None or any(base.__name__ == "AbPath" for base in type(args[2]).__mro__)):
            return TransformInfoObjectConfigAndManipulatorFactory.__dict__["getInstance_j3_1"].__get__(self, TransformInfoObjectConfigAndManipulatorFactory)(*args)
        if len(args) == 3:
            return TransformInfoObjectConfigAndManipulatorFactory.__dict__["getInstance_j3_2"].__get__(self, TransformInfoObjectConfigAndManipulatorFactory)(*args)
        implementation = TransformInfoObjectConfigAndManipulatorFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, TransformInfoObjectConfigAndManipulatorFactory)(*args)
        return super(TransformInfoObjectConfigAndManipulatorFactory, self).getInstance(*args)
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.w3c.dom.Document import Document
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _TransformInfoObjectConfigAndManipulatorFactory_instance():
    return TransformInfoObjectConfigAndManipulatorFactory()

lazy_static(TransformInfoObjectConfigAndManipulatorFactory, "instance", _TransformInfoObjectConfigAndManipulatorFactory_instance)

