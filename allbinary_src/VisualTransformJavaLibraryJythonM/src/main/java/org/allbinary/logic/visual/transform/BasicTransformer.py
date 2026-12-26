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
# package org.allbinary.logic.visual.transform

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.visual.transform.AbTransformer import AbTransformer


@java_inherited_overloads
class BasicTransformer(AbTransformer):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("streamUtil", None)
        vars(self).setdefault("abeClientInformation", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        self.logUtil = LogUtil.getInstance()
        self.streamUtil = StreamUtil.getInstance()
        if "abeClientInformation" not in vars(self): self.abeClientInformation = None
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", transformInfoInterface="TransformInfoInterface")
    def __init__(self, abeClientInformation, transformInfoInterface):
        BasicTransformer._java_defaults(self)
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(BasicTransformer, self).__init__(transformInfoInterface)
        BasicTransformer._init_fields(self)
        self.abeClientInformation = abeClientInformation
        self.setTemplateAsInputStream()
    

    # throws Exception
    @java_hints(file="AbFile")
    def setEncryptedTemplateFileAsInputStream(self, file):
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.data.tree.dom.BasicUriResolver import BasicUriResolver
        from ab.org.allbinary.logic.control.crypt.jcehelper.AbCrypt import AbCrypt
        from ab.org.allbinary.logic.control.crypt.jcehelper.KeySpecFactory import KeySpecFactory
        from ab.org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.AbKeys import AbKeys
        from ab.org.allbinary.logic.visual.transform.info.template.TransformInfoTemplateData import TransformInfoTemplateData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        outputStream = None
        inputStream = None
        try:
            outputStream = ByteArrayOutputStream()
            inputStream = AbFileInputStream.createFromAbFile(file)
            outputStream = self.streamUtil.get(inputStream, outputStream, [0] * (16384))
            abCrypt = AbCrypt(KeySpecFactory.DESEDE, AbKeys.getInstance().getKey(self.abeClientInformation, file.getAbsolutePath()))
            decrypted = abCrypt.decrypt(outputStream.toByteArray())
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORY):
                self.logUtil.putF("Decrypted Template: \n" + java_str(java_new_string(decrypted)), self, "setEncryptedTemplateFileAsInputStream(file)")
            self.setInputStream(ByteArrayInputStream(decrypted))
            self.setURIResolver(BasicUriResolver(TransformInfoTemplateData.getInstance().ENCRYPTED_EXTENSION))
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORYERROR):
                stringBuffer = StringMaker()
                stringBuffer.append("Failed to get Encrypted File: ")
                stringBuffer.append(file.getPath())
                stringBuffer.append(" \nName:")
                stringBuffer.append(file.getName())
                self.logUtil.put(unicode(stringBuffer), self, "setEncryptedTemplateFileAsInputStream()", e)
            raise e
        finally:
            self.streamUtil.close(outputStream)
            self.streamUtil.close(inputStream)
    

    # throws Exception
    def setEncryptedTemplateAsInputStream(self):
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.data.tree.dom.BasicUriResolver import BasicUriResolver
        from ab.org.allbinary.logic.control.crypt.jcehelper.AbCrypt import AbCrypt
        from ab.org.allbinary.logic.control.crypt.jcehelper.KeySpecFactory import KeySpecFactory
        from ab.org.allbinary.logic.system.security.AbKeys import AbKeys
        from ab.org.allbinary.logic.visual.transform.info.template.TransformInfoTemplateData import TransformInfoTemplateData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        outputStream = None
        inputStream = None
        try:
            outputStream = ByteArrayOutputStream()
            inputStream = ByteArrayInputStream(java_get_bytes(self.getTransformInfoInterface().getTemplate()))
            outputStream = self.streamUtil.get(inputStream, outputStream, [0] * (16384))
            abCrypt = AbCrypt(KeySpecFactory.DESEDE, AbKeys.getInstance().getKey(self.abeClientInformation, self.getTransformInfoInterface().getName()))
            decrypted = abCrypt.decrypt(outputStream.toByteArray())
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORY):
                self.logUtil.putF("Decrypted Template: \n" + (_js if [_js for _js in (unicode(decrypted),)][0] is not None else "null"), self, "setEncryptedTemplateAsInputStream()")
            self.setInputStream(ByteArrayInputStream(decrypted))
            self.setURIResolver(BasicUriResolver(TransformInfoTemplateData.getInstance().ENCRYPTED_EXTENSION))
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORYERROR):
                self.logUtil.put("Failed to set with template: " + java_str(self.getTransformInfoInterface().getTemplateFilePath()), self, "setEncryptedTemplateFileAsInputStream()", e)
            raise e
        finally:
            self.streamUtil.close(outputStream)
            self.streamUtil.close(inputStream)
    

    # throws Exception
    def setTemplateAsInputStream(self):
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.data.tree.dom.BasicUriResolver import BasicUriResolver
        from ab.org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.io.path.PathUtil import PathUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.visual.transform.info.template.TransformInfoTemplateData import TransformInfoTemplateData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        inputStream = None
        outputStream = None
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORY):
                self.logUtil.putF(self.getTransformInfoInterface().log(), self, "setTemplateAsInputStream()")
            transformInfoTemplateData = TransformInfoTemplateData.getInstance()
            pathUtil = PathUtil.getInstance()
            if self.getTransformInfoInterface().getTemplateFilePath() is not None:
                extension = pathUtil.getExtensionWithAbPath(self.getTransformInfoInterface().getTemplateFilePath())
                filePath = pathUtil.getWithoutExtensionWithAbPath(self.getTransformInfoInterface().getTemplateFilePath())
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORY):
                    self.logUtil.putF(self.getTransformInfoInterface().log(), self, "setTemplateAsInputStream()")
                if java_compare_to(extension, transformInfoTemplateData.UNCRYPTED_EXTENSION) == 0:
                    stringBuffer = StringMaker()
                    stringBuffer.append(filePath)
                    stringBuffer.append(AbPathData.getInstance().EXTENSION_SEP)
                    stringBuffer.append(transformInfoTemplateData.ENCRYPTED_EXTENSION)
                    encFile = AbFile.createAbFile(unicode(stringBuffer))
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORY):
                        self.logUtil.putF(self.getTransformInfoInterface().log(), self, "setTemplateAsInputStream()")
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORY):
                        stringBuffer = StringMaker()
                        stringBuffer.append("Encrypted Template File isFile=")
                        stringBuffer.appendboolean(java_predicate(encFile, "isFile"))
                        stringBuffer.append("\nEncTemplateFilePath: ")
                        stringBuffer.append(encFile.getPath())
                        self.logUtil.putF(unicode(stringBuffer), self, "setTemplateAsInputStream()")
                    if java_predicate(encFile, "isFile"):
                        self.setEncryptedTemplateFileAsInputStream(encFile)
                        return
                    else:
                        file = AbFile.createAbFileFromAbPath(self.getTransformInfoInterface().getTemplateFilePath())
                        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORY):
                            self.logUtil.putF(self.getTransformInfoInterface().log(), self, "setTemplateAsInputStream()")
                        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORY):
                            self.logUtil.putF("Template File isFile=" + java_str(java_predicate(file, "isFile")), self, "setTemplateAsInputStream()")
                        if java_predicate(file, "isFile"):
                            inputStream = AbFileInputStream.createFromAbFile(file)
                            outputStream = ByteArrayOutputStream()
                            outputStream = self.streamUtil.get(inputStream, outputStream, [0] * (16384))
                            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORY):
                                self.logUtil.putF("Template: " + (_js if [_js for _js in (unicode(outputStream),)][0] is not None else "null"), self, "getTemplateAsInputStream()")
                            self.setInputStream(ByteArrayInputStream(outputStream.toByteArray()))
                            self.setURIResolver(BasicUriResolver(transformInfoTemplateData.UNCRYPTED_EXTENSION))
                            return
                elif java_compare_to(extension, transformInfoTemplateData.ENCRYPTED_EXTENSION) == 0:
                    stringBuffer = StringMaker()
                    stringBuffer.append(filePath)
                    stringBuffer.append(AbPathData.getInstance().EXTENSION_SEP)
                    stringBuffer.append(transformInfoTemplateData.ENCRYPTED_EXTENSION)
                    file = AbFile.createAbFile(unicode(stringBuffer))
                    if java_predicate(file, "isFile"):
                        self.setEncryptedTemplateFileAsInputStream(file)
                else:
                    raise Exception("View Template File Type Is Not Recognized: " + java_str(self.getTransformInfoInterface().getTemplateFilePath()))
            else:
                self.setEncryptedTemplateAsInputStream()
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORYERROR):
                self.logUtil.put("Failed to get Template Data", self, "setTemplateAsInputStream()", e)
            raise e
        finally:
            self.streamUtil.close(outputStream)
            self.streamUtil.close(inputStream)
        raise Exception("Error setTemplateAsInputStream()")
# from java.io.ByteArrayInputStream import ByteArrayInputStream
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from java.io.InputStream import InputStream
# from javax.xml.transform.URIResolver import URIResolver
# from org.allbinary.data.tree.dom.BasicUriResolver import BasicUriResolver
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.crypt.jcehelper.AbCrypt import AbCrypt
# from org.allbinary.logic.control.crypt.jcehelper.KeySpecFactory import KeySpecFactory
# from org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.io.path.PathUtil import PathUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.security.AbKeys import AbKeys
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.logic.visual.transform.info.template.TransformInfoTemplateData import TransformInfoTemplateData
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


