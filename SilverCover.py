import os
import sys
from Crypto.Cipher import AES
import rsa
from colorama import *
from argparse import *
from hashlib import *
from random import *
from base64 import *
from PyPDF2 import *
from PIL import *

class Loader:
    def __init__(self):
        self.n = None

    def Load(self, FileName : str) -> bytes:
        try:
            f = open(FileName, 'rb')
            d = f.read()
            f.close()
            if Verbose == True:
                print(Cyan + f'File {FileName} Loaded..' + Reset)
            return d
        except Exception as e:
            print(Red + f'Error Happened in Loader.Load() : {str(e)}')
            sys.exit(0)

    def SaveFile(self, FileName : str, FileData : bytes):
        try:
            f = open(FileName, 'wb')
            f.write(FileData)
            f.close()
            if Verbose == True:
                print(Cyan + f'File {FileName} Saved..' + Reset)
        except Exception as e:
            print(Red + f'Error Happened in Loader.SaveFile() : {str(e)}' + Reset)
            sys.exit(0)

class KeyGenerator:
    def __init__(self):
        self.al : list[str] = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9',
                   'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j',
                    'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't',
                    'u', 'v', 'w', 'x', 'y', 'z',
                    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
                    'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T',
                    'U', 'V', 'W', 'X', 'Y', 'Z',
                    '!', '@', '#', '$', '^', '&', '*', '(', ')',
                    '-', '_', '=', '+', '[', ']', '{', '}', '|', ';',
                    ':', '"', '<', '>', ',', '.', '?', '/', '`', '~']
        self.defMinorKeys : list[str] = ['AG/}<;802|?!', 'WkBMfX&&D*:[', '2u^{=,kCA"~,', '/D@0Ru4J{;^x', 'qp{-_5S2=*b3', '{mdNw+O8C$1v', 
                                         'GRkeg{of*3^N', '8j.@},kF8CK;', 'gKO)}&98K3fv', 'J/ixrCQlevU-', 'MV1Ic+f6#O/]', '8QDv4T.z,N"0', 
                                         'F5/23y_ZR#^)', 'Y@encZ`nQu!`', 'prNzuvo:I~W4', '=6NNl$!uZ_H(', '-^}&{)2VR3PA', 'E3N0xgi~}:TR', 
                                         '.8LAw`Eve0iQ', 'b8p[`2OR3FBH', ':ScEi0m$T-O6', 'olK7$$;lxnOT', 'HJueFp.d350p', ')AR:m{PK!yo_', 
                                         ']]&]9Kfw@S91', 'Ut7n:2#@}^~u', '(*,;sYdqwkDf', '0Us?Q-m7!]b`', '8_8FdZIF}fAB', 'E-asGy/LXo=p']
        self.defMajorKeys : list[str] = ['::?j.w*5G>r&1TAUZ>:u1_1K01;l=)(S', '16"Ki/K5@?kXq(mG6>I$?mK=xQt#RVjm', '/&J|<GTGG_fs8o(Pmq6*mwma>7iGp_G`', 
                                         '"<Jkh}>ITL<>Yid!o9,=h~XvRPEYLe@F', 'lNK)9c<n8eU]+H]dpb84mIYZNpc}dYQi', '~A.BZsKJrRF=j5PCPbw4[4`PvG=Ol(kG', 
                                         '//ElC$C(kZ^kEVY0fIV/Q<e1d6a5g=H[', '8*PY}r.PM;6Y/I$jchdWjD&J*[am)!U@', '=PeEK1dLl#3]U1-S!6.T[eqr=Wj+I9P#', 
                                         'cPPMNC7dW.bWp$va*ZA:v6=ZINsXcH2|', '$wEe7Oc2`iZLa2;-KfC/VH_7=_|Nxir.', ']n-cr]jF|UcvB9i0"4dRa~B3t1f)P;OA', 
                                         'Q58w9e`PFNwniyS@4K^ohSa26Y:]zp$;', 'N]#q7S^N>K"!fh(qa)LZUoXt=>j6a6B2', '#K[UcaZ&c#_vLyw$VdWtG&!U)6L(WtI>', 
                                         'zDrhie)NmK&IeP#djwm{9hHG`zMXRdfZ', '[[f[HkdTlC}4!PHe![9u9F"UC;Lm1CAj', '>C-b+;JaIlaJWHKw,j{}D-lA;G:?GX7V', 
                                         'Q/<($5bxjzJ+BNTMb/b*dvjiw0-DW6VT', '90*K4nAAl;;/hiM=W?0iF><`t7y3WI+2', 'CpMs~]7CJa7}pO{=NQb/HLv1iS+hv/<R', 
                                         'YKBXQibAo9"qH*I8$=JHI[7sh!>;<N][', '@R$tqMKLH+Wv9_ccp&CjDM^Nvx+VI+sR', '"Yv*GAk2R~ocm(`^~54>PQzf;Fz{ZOS}', 
                                         ']p$7p^h)`.lB"zSBem`D}dMdfSEjHjLp', 'ZC#J-OtD9/KBRkKA}-<q0A)TpXZ$Q)h/', 'bd@Uy^[)C$mya0u9"<hZgr0?jzLfv*Y*', 
                                         'og(X>jn2aJ34Va&n+"#8+-Ox:Cu>a8vq', '_[5N!:<sca+2k2XQ?IHtqk"/*Zb@t0WS', 'rF!?)(h2Qn{XWOCq)Y;B8(Bc5y]DVA2_']

    def GenerateRandomMinorKey(self) -> str:
        try:
            k : str = ''
            if Verbose == True:
                print(Cyan + 'Generating Random Minor Key..' + Reset)
            for x in range(12):
                c = choice(self.al)
                k = k+c
                if Verbose == True:
                    print(Magenta + f'Generated : {k}' + Reset)
            vm = self.ValidateMinorKey(k)
            if vm == True:
                return k
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.GenerateRandomMinorKey() : {str(e)}' + Reset)
            sys.exit(0)

    def GenerateRandomMajorKey(self) -> str:
        try:
            k : str = ''
            if Verbose == True:
                print(Cyan + 'Generating Random Major Key..' + Reset)
            for x in range(32):
                c = choice(self.al)
                k = k+c
                if Verbose == True:
                    print(Magenta + f'Generated : {k}' + Reset)
            vm = self.ValidateMajorKey(k)
            if vm == True:
                return k
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.GenerateRandomMajorKey() : {str(e)}' + Reset)
            sys.exit(0)

    def ValidateMinorKey(self, MinorKey : str) -> bytes:
        try:
            if len(MinorKey) == 12:
                if Verbose == True:
                    print(Cyan + f'Minor Key {MinorKey} Validated..' + Reset)
                return True
            else:
                print(Grey + 'Minor Key Length Must be equal to 12 digits' + Reset)
                return False
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.ValidateMinorKey() : {str(e)}' + Reset)
            sys.exit(0)

    def ValidateMajorKey(self, MajorKey : str) -> bool:
        try:
            if len(MajorKey) == 32:
                if Verbose == True:
                    print(Cyan + f'Major Key {MajorKey} Validated..' + Reset)
                return True
            else:
                print(Grey + 'Major Key Length Must be equal to 32 digits' + Reset)
                return False
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.ValidateMajorKey() : {str(e)}' + Reset)
            sys.exit(0)

    def GenerateRandomMinorKeyList(self, Count : int) -> list[str]:
        try:
            l : list[str] = []
            if Verbose == True:
                print(Cyan + 'Generating Random Minor Key List' + Reset)
            for x in range(Count):
                k = self.GenerateRandomMinorKey()
                l.append(k)
                if Verbose == True:
                    print(Cyan + f'Minor Key {k} Added To The List' + Reset)
            return l
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.GenerateRandomMinorKeyList() : {str(e)}' + Reset)
            sys.exit(0)

    def GenerateRandomMajorKeyList(self, Count : int) -> list[str]:
        try:
            l : list[str] = []
            if Verbose == True:
                print(Cyan + 'Generating Random Major Key List' + Reset)
            for x in range(Count):
                k = self.GenerateRandomMajorKey()
                l.append(k)
                if Verbose == True:
                    print(Cyan + f'Major Key {k} Added To The List' + Reset)
            return l
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.GenerateRandomMajorKeyList() : {str(e)}' + Reset)
            sys.exit(0)

    def GenerateSplitter(self, DigitCount : int) -> str:
        try:
            s : str = ''
            for x in range(DigitCount):
                c = choice(self.al)
                s = s+c
                if Verbose == True:
                    print(Cyan + f'Splitter : {s}' + Reset)
            return s          
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.GenerateSplitter() : {str(e)}' + Reset)
            sys.exit(0)

    def GenerateRandomSplitterList(self, Count : int, digitcount : int) -> list[str]:
        try:
            l : list[str] = []
            for x in range(Count):
                s : str = self.GenerateSplitter(digitcount)
                l.append(s)
                if Verbose == True:
                    print(Cyan + f'The Splitter {s} Was Added To The Splitter List' + Reset)
            return l
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.GenerateRandomSplitterList() : {str(e)}' + Reset)
            sys.exit(0)

class Injector:
    def __init__(self):
        self.l = Loader()
        self.SplitList : list[str] = ['/lC9wZxD`yTN"DYy@KxMBw*g??sN@KpmKEK_BC$|', '}?RJy3b{]>W-su+UfRga(Ce40TWqsu!.j.{5O(XE', 'kJPX`7bazV:>S.K1ggC:"T>>mg{fu(rR*VR_fXp~', 
                                      'l6{6?m#C;UOLcf[JsFUc3tOwN!b7R@sy^;Bp=hO9', 'e9#0LNR_6SK<0GeIl!1M*H_<R?-XL6X,5yC`;M25', 'R=htG2^XB;GP@hcM5<3UJ;<lQuG9+72]d7U/|qDf', 
                                      'r:+H0Q&X`Tj/O6m&2_~Cag]e:,QyDJhGm~[Bj"Oh', 'mhROUQ7UZVF;=[[&fgWJ3QnlGd#!Thmn!`,=qrno', 'w/=P#-qL4_EfhjIj,9_-!*:,u{a}&cyzsfB}VwBa', 
                                      'hy($VK&BjbD=,jQ$Q]*V+,?O,7[9TT`]U+yJW(Bd', '-YUqn6kRBvH$gM_-xoe>5>Th4wN.czg-p;,>P-w!', 'o}"Gc+{-SAhUQwkktU*$0"a&zSv?p[]?0Lo>d?MS', 
                                      'Dr{xwRs/>cOLQimVYG{jNfi"Q#}<mxXKt({USOHc', 'gk3D0Xp<+YwML|0i}qEyKfR$i+N;i|O/IUzejnR1', '*^|5LQWB#nd4qT)0Otv"S+Hw0bUyk;!v=zWf]*nL', 
                                      'R"Igk]yaq1G+)WRSc-Iq[O~c!:y]FEhW/s>8=<Ab', 'hdK~1kj!lnm:5BnBI9S;tjX:;3af})]xm!MoC^ZS', 'qs4LmK?!IE6UWPHU5L]-*^+pJ!1_XcWNKA>gIcDl', 
                                      'uIuYU6Ktp5ywEUigQvXX>*$uJbTD~bD*mg2h<_!3', '-`XpST*&ui~7+Ix]2VW^|p_.z}7L#z!#XN$CdF;,', ')zOq+7i)ZgupX[4p^a?"0&jn3!,>idAF*~/A|zE^', 
                                      '$G3:lj12ILgs&{T7NYl82lbMp>==DGqu,sAdSNHg', '{EJtq^+-zLBsW^p"4FOP6"-5?~ENfXorx<mO1s[.', 'qBYz/LiKUGA?x2&"mH~?j&5})jo+:6K!(oXBQg]T', 
                                      '@lZYY9XYZy=`+$}Yy4(axC?Q4YnCW4pdzK<H_d]Q', 'y,G;&9K]9l|xZtQ7wt&zPpT[D![uykBdY_8<>&?z', '=ti5,K/YF]t^nzX={~KT(B6G(:>ra*yq*EG`+.*v', 
                                      '}3a>X/BV25v1Cec8Rd;ek}(BI~8M|ZH";i,lZPY*', '[=]V<8wsFD="Tq1ySG.;CfA|6{FAh:N`nKQ5;w}i', 'g9}K4nXQ#V0FUv.5{xb}P*i1fXs5>|0"/{TJdr_l']
        self.Splitter : list[bytes] = [b64encode(str(x).encode('utf-8')) for x in self.SplitList]
        if Verbose == True:
            print(Cyan + 'Injector Splitter Initialized..' + Reset)

    def Steg(self, Data1 : bytes, Data2 : bytes, splitter : str) -> bytes:
        try:
            split : bytes = b64encode(splitter.encode('utf-8'))
            nd = Data1 + split + Data2
            if Verbose == True:
                print(Cyan + 'Data Injected Using Steg..' + Reset)
            return nd
        except Exception as e:
            print(Red + f'Error Happened in Injector.Steg() : {str(e)}' + Reset)
            sys.exit(0)

    def DeSteg(self, Data : bytes, splitter : str) -> tuple[bytes]:
        try:
            splitt : bytes = b64encode(splitter.encode('utf-8'))
            sd : tuple[bytes]= Data.split(splitt)
            if Verbose == True:
                print(Cyan + 'Data Extracted Using DeSteg..' + Reset)
            return sd
        except Exception as e:
            print(Red + f'Error Happened in Injector.DeSteg() : {str(e)}' + Reset)
            sys.exit(0)

    def DefSteg(self, Data1 : bytes, Data2 : bytes) -> bytes:
        try:
            split : str = choice(self.SplitList)
            if Verbose == True:
                print(Cyan + f'Splitter Chosen : {split}' + Reset)
            splitter : bytes = b64encode(split.encode('utf-8'))
            nd = Data1 + splitter + Data2
            if Verbose == True:
                print(Cyan + 'Data Injected Using Defualt Steg..' + Reset)
            return nd
        except Exception as e:
            print(Red + f'Error Happened in Injector.DefSteg() : {str(e)}' + Reset)
            sys.exit(0)

    def DefDeSteg(self, Data : bytes) -> tuple[bytes]:
        try:
            sd : tuple[bytes] = None
            for split in self.SplitList:
                if Verbose == True:
                    print(Cyan + f'Trying Splitter : {str(split)}' + Reset)
                splitter : bytes = b64encode(str(split).encode('utf-8'))
                try:
                    sd = Data.split(splitter)
                    if len(sd) != 2:
                        continue
                    if Verbose == True:
                        print(Cyan + f'Data Extracted Using Defualt DeSteg with Splitter : {str(split)}' + Reset)
                    break
                except Exception as e:
                    continue
            return sd
        except Exception as e:
            print(Red + f'Error Happened in Injector.DefDeSteg() : {str(e)}' + Reset)
            sys.exit(0)

    def StegFile(self, StegFileName : str, InjectFileName : str):
        try:
            StegFileData = self.l.Load(StegFileName)
            InjectFileData = self.l.Load(InjectFileName)
            FinalData : bytes = None
            if Splitter == 'def':
                FinalData = self.DefSteg(StegFileData, InjectFileData)
            else:
                FinalData = self.Steg(StegFileData, InjectFileData, Splitter)
            NewFileName = StegFileName + '.s' if OutputFileName in [None, 'None', ''] else OutputFileName
            self.l.SaveFile(NewFileName, FinalData)
            if Verbose == True:
                print(Cyan + f'File {InjectFileName} Injected into {StegFileName} and Saved as {NewFileName}..' + Reset)
        except Exception as e:
            print(Red + f'Error Happened in Injector.StegFile() : {str(e)}' + Reset)
            sys.exit(0)

    def DeStegFile(self, DeStegFileName : str):
        try:
            StegFileData = self.l.Load(DeStegFileName)
            FileData : bytes = None
            StegData : bytes = None
            if Splitter == 'def':
                FileData, StegData = self.DefDeSteg(StegFileData)
            else:
                FileData, StegData = self.DeSteg(StegFileData, Splitter)
            NewFileName = DeStegFileName.replace('.s', '') if OutputFileName in [None, 'None', ''] else OutputFileName
            self.l.SaveFile(NewFileName, FileData)
            self.l.SaveFile('StegData', StegData)
            if Verbose == True:
                print(Cyan + f'File {DeStegFileName} DeStegged and Saved as {NewFileName} and StegData..' + Reset)
        except Exception as e:
            print(Red + f'Error Happened in Injector.DeStegFile() : {str(e)}' + Reset)
            sys.exit(0)

    def StegPhoto(self, StegPhotoFileName : str, InjectData : bytes):
        try:
            pass
        except Exception as e:
            print(Red + f'Error Happened in Injector.StegPhoto() : {str(e)}' + Reset)
            sys.exit(0)

    def DeStegPhoto(self, DeStegPhotoFileName : str):
        try:
            pass
        except Exception as e:
            print(Red + f'Error Happened in Injector.DeStegPhoto() : {str(e)}' + Reset)
            sys.exit(0)

class Encryptor:
    def __init__(self):
        try:
            self.l = Loader()
            self.i = Injector()
            self.kg = KeyGenerator()
            self.defMnk : list[str] = self.kg.defMinorKeys
            self.defMjk : list[str] = self.kg.defMajorKeys
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.__init__() : {str(e)}' + Reset)
            sys.exit(0)

    def ValidateMajorKey(self, MajorKey : str) -> bool:
        try:
            if len(MajorKey) == 32:
                if Verbose == True:
                    print(Cyan + f'Major Key {MajorKey} Validated..' + Reset)
                return True
            else:
                print(Grey + 'Major Key Length Must be equal to 32 digits' + Reset)
                return False
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.ValidateMajorKey() : {str(e)}' + Reset)
            sys.exit(0)

    def ValidateMinorKey(self, MinorKey : str) -> bool:
        try:
            if len(MinorKey) == 12:
                if Verbose == True:
                    print(Cyan + f'Minor Key {MinorKey} Validated..' + Reset)
                return True
            else:
                print(Grey + 'Minor Key Length Must be equal to 12 digits' + Reset)
                return False
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.ValidateMinorKey() : {str(e)}' + Reset)
            sys.exit(0)

    def AESEncrypt(self, Data : bytes, MajorKey : str, MinorKey : str) -> tuple[bytes]:
        try:
            mv : bool = True if self.ValidateMinorKey(MinorKey) == True and self.ValidateMajorKey(MajorKey) == True else False
            if mv == True:
                mnk = MinorKey.encode('utf-8')
                mjk = MajorKey.encode('utf-8')
                a = AES.new(key=mjk, mode=AES.MODE_GCM, nonce=mnk)
                cipher, tag = a.encrypt_and_digest(Data)
                if Verbose == True:
                    print(Cyan + 'AES Data Encrypted..' + Reset)
                return (cipher, tag)
            else:
                sys.exit(0)
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.AESEncrypt() : {str(e)}' + Reset)
            sys.exit(0)

    def AESDecrypt(self, Data : bytes, Tag : bytes, MajorKey : str, MinorKey : str) -> bytes:
        try:
            mv : bool = True if self.ValidateMinorKey(MinorKey) == True and self.ValidateMajorKey(MajorKey) == True else False
            if mv == True:
                mnk = MinorKey.encode('utf-8')
                mjk = MajorKey.encode('utf-8')
                a = AES.new(key=mjk, mode=AES.MODE_GCM, nonce=mnk)
                plain = a.decrypt_and_verify(Data, Tag)
                if Verbose == True:
                    print(Cyan + 'AES Data Decrypted..' + Reset)
                return plain
            else:
                sys.exit(0)
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.AESDecrypt() : {str(e)}' + Reset)
            sys.exit(0)

    def DefAESEncrypt(self, Data : bytes) -> tuple[bytes]:
        try:
            mnk : bytes = choice(self.defMnk).encode('utf-8')
            mjk : bytes = choice(self.defMjk).encode('utf-8')
            a = AES.new(key=mjk, mode=AES.MODE_GCM, nonce=mnk)
            CipherData, Tag = a.encrypt_and_digest(Data)
            if Verbose == True:
                print(Green + f'Data Was Encrypted by Defualt Major Key {mjk.decode('utf-8')} and Default Minor Key {mnk.decode('utf-8')}' + Reset)
            return(CipherData, Tag)
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.DefAESEncrypt() : {str(e)}' + Reset)
            sys.exit(0)

    def DefAESDecrypt(self, Data : bytes, Tag : bytes) -> bytes:
        try:
            for x in self.defMjk:
                for y in self.defMnk:
                    try:
                        if Verbose == True:
                            print(Cyan + f'Trying Major Key {x} and Minor Key {y}' + Reset)
                        mnk : bytes = y.encode('utf-8')
                        mjk : bytes = x.encode('utf-8')
                        a = AES.new(key=mjk, mode=AES.MODE_GCM, nonce=mnk)
                        plain = a.decrypt_and_verify(Data, Tag)
                        if Verbose == True:
                            print(Green + 'Data Decrypted Successfully..' + Reset)
                        return plain
                    except Exception as crypt:
                        continue
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.DefAESDecrypt() : {str(e)}' + Reset)
            sys.exit(0)

    def RSAEncrypt(self, Data : bytes) -> bytes:
        try:
            puk = rsa.PublicKey(20297768998920710948566957692911632459181885511139138802377399903332400110486012369702459168570678588699444962080509870646721226080363238185198146221155304361042885813184024656100646116965161860597941527466729184389920596184769813419436181167516470318930468811142872899794424299953624681245365089369955010315852272570863590878860857551636083468886151989555761203969998409795533082736501106809059815676681719298502845770739658665237813750846241844782852292513140511692856701973937847766050564141678259053603277533047191086292210563871495613417280012378032354236409416607540631334161097002870857244462174918458513992419, 
                                65537)
            c = rsa.encrypt(Data, puk)
            if Verbose == True:
                print(Cyan + 'RSA Data Encrypted' + Reset)
            return c
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.RSAEncrypt() : {str(e)}' + Reset)
            sys.exit(0)

    def RSADecrypt(self, Data : bytes) -> bytes:
        try:
            pvk = rsa.PrivateKey(20297768998920710948566957692911632459181885511139138802377399903332400110486012369702459168570678588699444962080509870646721226080363238185198146221155304361042885813184024656100646116965161860597941527466729184389920596184769813419436181167516470318930468811142872899794424299953624681245365089369955010315852272570863590878860857551636083468886151989555761203969998409795533082736501106809059815676681719298502845770739658665237813750846241844782852292513140511692856701973937847766050564141678259053603277533047191086292210563871495613417280012378032354236409416607540631334161097002870857244462174918458513992419, 
                                 65537, 
                                 20162733411641320223120641969669655076143246237402827031654959963178701795821442716023006764623338675907084036138414530554834651251319516747708691535215702110384254838092881717759558155859270370733884544297290639378797026599092110157906447200611711464252139250716574891275414137834824913767837043920131529915028841419334169197421272313278691591178107025967557938652517694738268339400935311125049497766074939217160809541732185186606366426777837728509065803146093277775856466763673229504602864686155932668354991899234454416676577490481577701659336090319814162066744433526472571027843269741641194536998493164307062268881, 
                                 2331397915236034016851563210041123532860570149306846420039927911042796419560865361727275185277497266698788214480254857311709101551194252821723608740692074006933459556769971245555282687424079660941660426908801961406674401341885107720129202587081973086588092762072248723438782083576484216148323984214264144329808000859961167983467, 
                                 8706265398228142515451891283339361981366160308286588887413580587340018961203850182442536481776366649421619081954306833973897036125874368277382846022633529107255869818603070518528681046692283530434941449490538519922259409699807367155467766510965588816783421308323169399634892534262819044457)
            p = rsa.decrypt(Data, pvk)
            if Verbose == True:
                print(Cyan + 'RSA Data Decrypted' + Reset)
            return p
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.RSADecrypt() : {str(e)}' + Reset)
            sys.exit(0)

    def EncryptFile(self, FileName : str):
        try:
            Tag : bytes = None
            CipherFileData : bytes = None
            FinalData : bytes = None
            FileData = self.l.Load(FileName)
            if MinorKey == 'def' and MajorKey == 'def':
                CipherFileData, Tag = self.DefAESEncrypt(FileData)
            else:
                CipherFileData, Tag = self.AESEncrypt(FileData, MajorKey, MinorKey)
            CipherTag = self.RSAEncrypt(Tag)
            if Splitter == 'def':
                FinalData = self.i.DefSteg(CipherFileData, CipherTag)
            else:
                FinalData = self.i.Steg(CipherFileData, CipherTag, Splitter)
            NewFileName = OutputFileName if OutputFileName not in [None, 'None', ''] else FileName + '.e'
            self.l.SaveFile(NewFileName, FinalData)
            if Verbose == True:
                print(Cyan + f'File {FileName} Encrypted and Saved as {NewFileName}..' + Reset)
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.EncryptFile() : {str(e)}' + Reset)
            sys.exit(0)

    def DecryptFile(self, FileName : str):
        try:
            FileData : bytes = None
            CipherFileData : bytes = None
            CipherTag : bytes = None
            Data = self.l.Load(FileName)
            if Splitter == 'def':
                CipherFileData, CipherTag = self.i.DefDeSteg(Data)
            else:
                CipherFileData, CipherTag = self.i.DeSteg(Data, Splitter)
            Tag = self.RSADecrypt(CipherTag)
            if MinorKey == 'def' and MajorKey == 'def':
                FileData = self.DefAESDecrypt(CipherFileData, Tag)
            else:
                FileData = self.AESDecrypt(CipherFileData, Tag, MajorKey, MinorKey)
            NewFileName = OutputFileName if OutputFileName not in [None, 'None', ''] else FileName.replace('.e', '')
            self.l.SaveFile(NewFileName, FileData)
            if Verbose == True:
                print(Cyan + f'File {FileName} Decrypted and Saved as {NewFileName}..' + Reset)
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.DecryptFile() : {str(e)}' + Reset)
            sys.exit(0)

    def EncryptText(self, Text : str):
        try:
            PlainData : bytes = Text.encode('utf-8')
            if MinorKey == 'def' and MajorKey == 'def':
                CipherData, DecryptionTag = self.DefAESEncrypt(PlainData)
                Tag = self.RSAEncrypt(DecryptionTag)
                TxtFileData = self.i.Steg(CipherData, Tag)
                self.l.SaveFile('Txt.e', TxtFileData)
                print(Cyan + f'Cipher Data : {str(CipherData)}' + Reset)
                print(Green + f'Cipher Decryption Tag : {str(DecryptionTag)}' + Reset)
            else:
                CipherData, DecryptionTag = self.AESEncrypt(PlainData, MajorKey, MinorKey)
                TxtFileData = self.i.Steg(CipherData, DecryptionTag)
                EncryptedFileName = OutputFileName if OutputFileName not in [None, 'None', ''] else 'Txt.e'
                self.l.SaveFile(EncryptedFileName, TxtFileData)
                print(Cyan + f'Cipher Data : {str(CipherData)}' + Reset)
                print(Green + f'Decryption Tag : {str(DecryptionTag)}' + Reset)
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.EncryptText() : {str(e)}' + Reset)
            sys.exit(0)

    def DecryptText(self, EncryptedTxtFileName : str):
        try:
            StegCipherData : bytes = self.l.Load(EncryptedTxtFileName)
            c = self.i.DeSteg(StegCipherData)
            if Verbose == True:
                print(Cyan + f'Cipher Data : {str(c[0])}' + Reset)
                print(Cyan + f'Cipher Tag : {str(c[1])}' + Reset)
            CipherData : bytes = c[0]
            CipherTag : bytes = c[1]
            Tag : bytes = self.RSADecrypt(CipherTag) 
            if MinorKey == 'def' and MajorKey == 'def':
                PlainData = self.DefAESDecrypt(CipherData, Tag)
                print(Green + f'Decrypted Plain Text : {PlainData.decode('utf-8')}' + Reset)
            else:
                PlainData = self.AESDecrypt(CipherData, Tag, MajorKey, MinorKey)
                print(Green + f'Decrypted Plain Text : {PlainData.decode('utf-8')}' + Reset)
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.DecryptText() : {str(e)}' + Reset)
            sys.exit(0)

class PlayGround:
    def __init__(self):
        self.n = None

    def Home(self):
        try:
            print(Cyan + '****************** Silver Cover ******************' + Reset)
            if EncFileName not in [None, 'None', '']:
                if Verbose == True:
                    print(Cyan + f'Encrypted File Name : {EncFileName}' + Reset)
                if MajorKey not in [None, 'None', ''] and MinorKey not in [None, 'None', '']:
                    e = Encryptor()
                    e.EncryptFile(EncFileName)
                else:
                    print(Grey + 'Major Key and Minor Key are required for Encryption..' + Reset)
                    sys.exit(0)
            elif DecFileName not in [None, 'None', '']:
                if Verbose == True:
                    print(Cyan + f'Decrypted File Name : {DecFileName}' + Reset)
                if MajorKey not in [None, 'None', ''] and MinorKey not in [None, 'None', '']:
                    d = Encryptor()
                    d.DecryptFile(DecFileName)
                else:
                    print(Grey + 'Major Key and Minor Key are required for Decryption..' + Reset)
                    sys.exit(0)
            elif StegFileName not in [None, 'None', '']:
                if Verbose == True:
                    print(Cyan + f'Steg File Name : {StegFileName}' + Reset)
                if InjectFileName not in [None, 'None', '']:
                    i = Injector()
                    i.StegFile(StegFileName, InjectFileName)
                else:
                    print(Grey + 'Inject File Name is required for Steg..' + Reset)
                    sys.exit(0)
            elif DeStegFileName not in [None, 'None', '']:
                if Verbose == True:
                    print(Cyan + f'DeSteg File Name : {DeStegFileName}' + Reset)
                i = Injector()
                i.DeStegFile(DeStegFileName)
            elif GenerateMinorKey == True:
                kg = KeyGenerator()
                RandomMinorKey : str = kg.GenerateRandomMinorKey()
                print(Green + f'Generated Minor Key : {RandomMinorKey}' + Reset)
            elif GenerateMajorKey == True:
                kg = KeyGenerator()
                RandomMajorKey : str = kg.GenerateRandomMajorKey()
                print(Green + f'Generated Major Key : {RandomMajorKey}' + Reset)
            elif GenerateMinorKeyList not in [None, 'None', ''] and GenerateMinorKeyList != 0:
                kg = KeyGenerator()
                MinorKeyList : list[str] = kg.GenerateRandomMinorKeyList(GenerateMinorKeyList)
                print(MinorKeyList)
            elif GenerateMajorKeyList not in [None, 'None', ''] and GenerateMinorKeyList != 0:
                kg = KeyGenerator()
                MajorKeyList : list[str] = kg.GenerateRandomMajorKeyList(GenerateMajorKeyList)
                print(MajorKeyList)
            elif EncryptText not in [None, 'None', '']:
                e = Encryptor()
                e.EncryptText(EncryptText)
            elif DecryptText not in [None, 'None', '']:
                e = Encryptor()
                e.DecryptText(DecryptText)
            elif GenerateSplitter not in [None, 'None', ''] and GenerateSplitter != 0:
                kg = KeyGenerator()
                Split : str = kg.GenerateSplitter(GenerateSplitter)
                print(Green + f'Generated Splitter : {Split}' + Reset)
            elif ZeroCount == False and NoneBool == False:
                kg = KeyGenerator()
                SplitterList : list[str] = kg.GenerateRandomSplitterList(GenerateSplitterList, DigitCount)
                print(str(SplitterList))
        except Exception as e:
            print(Red + f'Error Happened in PlayGround.Home() : {str(e)}' + Reset)
            sys.exit(0)

if __name__ == '__main__':

    Red = Fore.RED + Style.BRIGHT
    Green = Fore.GREEN + Style.BRIGHT
    Cyan = Fore.CYAN + Style.BRIGHT
    Grey = Fore.LIGHTBLACK_EX + Style.BRIGHT
    Black = Fore.BLACK + Style.BRIGHT
    Magenta = Fore.MAGENTA + Style.BRIGHT
    Reset = Fore.RESET + Style.RESET_ALL

    p = ArgumentParser()
    p.add_argument('-v', action='store_true', help='Verbose')
    p.add_argument('-e', type=str, help='File Name To Be Encrypted')
    p.add_argument('-d', type=str, help='File Name To Be Decrypted')
    p.add_argument('-mnk', type=str, help='AES Minor Key') #The Minor Key Will Be Used For The Encryption/Decryption If The User Don't Know What To Write Just Type 'def'
    p.add_argument('-mjk', type=str, help='AES Major Key') #The Major Key Will Be Used For The Encryption/Decryption If The User Don't Know What To Write Just Type 'def'
    p.add_argument('-s', type=str, help='File Name Used For Steg')
    p.add_argument('-f', type=str, help='File Name Injected Into Steg')
    p.add_argument('-ds', type=str, help='File Name Used For DeSteg')
    p.add_argument('-gmnk', action='store_true', help='Generate Random Minor Key') #For The User To Generate Their Own Unique Minor Key Away From The Default Minor Key List ('def')
    p.add_argument('-gmjk', action='store_true', help='Generate Random Major Key') #For The User To Generate Their Own Unique Major Key Away From The Default Major Key List ('def')
    p.add_argument('-gmnkl', type=int, help='Generate Random Minor Key List') #In Case If The User Wanted To Change The Default Minor Key List ('def') With Another One With Their Own Count
    p.add_argument('-gmjkl', type=int, help='Generate Random Major Key List') #In Case If The User Wanted To Change The Default Major Key List ('def') With Another One With Their Own Count
    p.add_argument('-et', type=str, help='Encrypt Plain Text To Cipher Data')
    p.add_argument('-dt', type=str, help='Decrypt Cipher Data File To Plain Text')
    p.add_argument('-o', type=str, help='Output File Name')
    p.add_argument('-splt', type=str, help='Splitter For Steg/DeSteg')
    p.add_argument('-gsplit', type=int, help='Generate Random Splitter For Steg/DeSteg') #For The User To Generate Their Own Unique Minor Key Away From The Default Splitter List ('def')
    p.add_argument('-gsplitl', type=int, help='Generate Random Splitter List For Steg/DeSteg') #In Case If The User Wanted To Change The Default Splitter List ('def') With Another One With Their Own Count
    p.add_argument('-dc', type=int, help='Digit Count For Each Splitter In The Splitter List For Steg/DeSteg') #In Case If The User Wanted To Change The Default Splitter List ('def') With Another One With Their Own Count
    a = p.parse_args()

    EncFileName = str(a.e)
    DecFileName = str(a.d)
    MinorKey = str(a.mnk)
    MajorKey = str(a.mjk)
    StegFileName = str(a.s)
    InjectFileName = str(a.f)
    DeStegFileName = str(a.ds)
    GenerateMinorKeyList : int = a.gmnkl
    GenerateMajorKeyList : int = a.gmjkl
    EncryptText = str(a.et)
    DecryptText = str(a.dt)
    OutputFileName = str(a.o)
    Splitter : str = a.splt
    Verbose : bool = bool(a.v)
    GenerateMinorKey : bool = bool(a.gmnk)
    GenerateMajorKey : bool = bool(a.gmjk)
    GenerateSplitter : int = a.gsplit
    GenerateSplitterList : int = a.gsplitl
    DigitCount : int = a.dc

    ZeroCount : bool = True if GenerateSplitterList == 0 and DigitCount == 0 else False
    NoneBool : bool = True if GenerateSplitterList in [None, 'None', ''] and DigitCount in [None, 'None', ''] else False

    pg = PlayGround()
    pg.Home()
